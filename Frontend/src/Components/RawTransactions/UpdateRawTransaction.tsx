import { useState } from "react";
import Button from "../UI/Button";
import type { CreateRawTransaction, RawTransactionDetails } from "./Types";
import RawTransactionFormFields from "./RawTransactionFormFields";
import { updateRawTransaction } from "../../API/rawTransactionAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateRawTransactionProps = {
    existingDetails: RawTransactionDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableDetails(existing: RawTransactionDetails): CreateRawTransaction {
    return {
        last_four: existing.last_four,
        institution: existing.institution,
        to_raw: existing.to_raw,
        normalized_receiver: existing.normalized_receiver,
        amount: Number(existing.amount),
        currency_code: existing.currency_code,
        direction: existing.direction,
        payment_method: existing.payment_method,
        application: existing.application,
        external_ref: existing.external_ref ?? "",
        transaction_date: existing.transaction_date,
        confidence: Number(existing.confidence),
    };
}

function UpdateRawTransaction({
    existingDetails,
    refreshTableFunction,
}: UpdateRawTransactionProps) {
    const [details, setDetails] = useState<CreateRawTransaction>(() =>
        toEditableDetails(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateRawTransaction = {
                ...details,
                amount: Number(details.amount),
                confidence: Math.trunc(Number(details.confidence)),
                currency_code: details.currency_code.trim().toUpperCase(),
                external_ref: details.external_ref?.trim() ? details.external_ref.trim() : null,
            };
            const res = await updateRawTransaction(existingDetails.id, payload);
            showSuccess(res.message || "Raw transaction is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update raw transaction"));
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
                    onClick={() => setDetails(toEditableDetails(existingDetails))}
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

export default UpdateRawTransaction;
