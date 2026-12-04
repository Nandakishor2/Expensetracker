import { useState } from "react";
import Button from "../UI/Button";
import type { CreateTransaction } from "./Types";
import TransactionFormFields from "./TransactionFormFields";
import { createTransaction } from "../../API/transactionAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddTransactionProps = {
    financialSourceOptions: Record<string, string>;
    applicationOptions: Record<string, string>;
    expenditureOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

const DEFAULT_TRANSACTION_DETAILS: CreateTransaction = {
    transaction_type: "EXPENSE",
    transaction_status: "PENDING",
    transaction_amount: 0,
    financial_source_id: "",
    application_id: "",
    expenditure_id: "",
    transaction_note: "",
};

function AddTransaction({
    financialSourceOptions,
    applicationOptions,
    expenditureOptions,
    refreshTableFunction,
}: AddTransactionProps) {
    const [details, setDetails] = useState<CreateTransaction>(DEFAULT_TRANSACTION_DETAILS);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateTransaction = {
                ...details,
                transaction_amount: Number(details.transaction_amount),
            };
            const res = await createTransaction(payload);
            showSuccess(res.message || "Transaction created successfully.", 3000);
            setDetails(DEFAULT_TRANSACTION_DETAILS);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create transaction"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <TransactionFormFields
                transactionDetails={details}
                financialSourceOptions={financialSourceOptions}
                applicationOptions={applicationOptions}
                expenditureOptions={expenditureOptions}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setDetails((prev) => ({ ...prev, [name]: value }));
                }}
            />

            <div className="sm:col-span-9"></div>
            <div className="sm:col-span-3 flex gap-2 justify-end-safe">
                <Button
                    type="button"
                    variant="ghost"
                    onClick={() => setDetails(DEFAULT_TRANSACTION_DETAILS)}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Clear
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={handleCreate}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Adding..." : "Add"}
                </Button>
            </div>
        </div>
    );
}

export default AddTransaction;
