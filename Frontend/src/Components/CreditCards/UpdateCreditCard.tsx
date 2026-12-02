import { useState } from "react";
import Button from "../UI/Button";
import type { CreateCreditCard, CreditCardDetails } from "./Types";
import CreditCardFormFields from "./CreditCardFormFields";
import { updateCreditCard } from "../../API/creditCardAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateCreditCardProps = {
    existingDetails: CreditCardDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableCreditCard(existing: CreditCardDetails): CreateCreditCard {
    return {
        card_number: existing.card_number,
        bankName: existing.bankName,
        credit_limit: Number(existing.credit_limit),
        financial_source_id: existing.financial_source_id,
    };
}

function UpdateCreditCard({ existingDetails, refreshTableFunction }: UpdateCreditCardProps) {
    const [details, setDetails] = useState<CreateCreditCard>(() =>
        toEditableCreditCard(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateCreditCard = {
                ...details,
                credit_limit: Number(details.credit_limit),
            };
            const res = await updateCreditCard(existingDetails.id, payload);
            showSuccess(res.message || "Credit card is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update credit card"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <CreditCardFormFields
                creditCardDetails={details}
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
                    onClick={() => setDetails(toEditableCreditCard(existingDetails))}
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

export default UpdateCreditCard;
