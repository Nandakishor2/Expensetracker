import { useState } from "react";
import Button from "../UI/Button";
import type { CreateRawTransaction } from "./Types";
import RawTransactionFormFields from "./RawTransactionFormFields";
import { createRawTransaction } from "../../API/rawTransactionAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";
import { formatToISTDateInput } from "../../Utils/dateUtils";

type AddRawTransactionProps = {
    refreshTableFunction: () => Promise<void>;
};

function getDefaultDetails(): CreateRawTransaction {
    return {
        last_four: "",
        institution: "",
        to_raw: "",
        normalized_receiver: "",
        amount: 0,
        currency_code: "INR",
        direction: "DEBIT",
        payment_method: "UPI",
        application: "OTHER",
        external_ref: "",
        transaction_date: formatToISTDateInput(new Date()),
        confidence: 0,
    };
}

function AddRawTransaction({ refreshTableFunction }: AddRawTransactionProps) {
    const [details, setDetails] = useState<CreateRawTransaction>(getDefaultDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateRawTransaction = {
                ...details,
                amount: Number(details.amount),
                confidence: Math.trunc(Number(details.confidence)),
                currency_code: details.currency_code.trim().toUpperCase(),
                external_ref: details.external_ref?.trim() ? details.external_ref.trim() : null,
            };
            const res = await createRawTransaction(payload);
            showSuccess(res.message || "Raw transaction created successfully.", 3000);
            setDetails(getDefaultDetails());
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create raw transaction"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <RawTransactionFormFields
                rawTransactionDetails={details}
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
                    onClick={() => setDetails(getDefaultDetails())}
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

export default AddRawTransaction;
