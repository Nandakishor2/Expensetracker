import { useState } from "react";
import Button from "../UI/Button";
import type { CreateTransaction, TransactionDetails } from "./Types";
import TransactionFormFields from "./TransactionFormFields";
import { updateTransaction } from "../../API/transactionAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateTransactionProps = {
    existingDetails: TransactionDetails;
    financialSourceOptions: Record<string, string>;
    applicationOptions: Record<string, string>;
    expenditureOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

function toEditableTransaction(existing: TransactionDetails): CreateTransaction {
    return {
        transaction_type: existing.transaction_type,
        transaction_status: existing.transaction_status,
        transaction_amount: Number(existing.transaction_amount),
        financial_source_id: existing.financial_source_id,
        application_id: existing.application_id,
        expenditure_id: existing.expenditure_id,
        transaction_note: existing.transaction_note,
    };
}

function UpdateTransaction({
    existingDetails,
    financialSourceOptions,
    applicationOptions,
    expenditureOptions,
    refreshTableFunction,
}: UpdateTransactionProps) {
    const [details, setDetails] = useState<CreateTransaction>(() =>
        toEditableTransaction(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateTransaction = {
                ...details,
                transaction_amount: Number(details.transaction_amount),
            };
            const res = await updateTransaction(existingDetails.id, payload);
            showSuccess(res.message || "Transaction is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update transaction"));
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
                    onClick={() => setDetails(toEditableTransaction(existingDetails))}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Reset
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={handleUpdate}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Updating..." : "Update"}
                </Button>
            </div>
        </div>
    );
}

export default UpdateTransaction;
