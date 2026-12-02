import { useState } from "react";
import Button from "../UI/Button";
import type { CreateInvestment, InvestmentDetails } from "./Types";
import InvestmentFormFields from "./InvestmentFormFields";
import { updateInvestment } from "../../API/investmentAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateInvestmentProps = {
    existingDetails: InvestmentDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableInvestment(existing: InvestmentDetails): CreateInvestment {
    return {
        investment_number: existing.investment_number,
        investment_name: existing.investment_name,
        investment_amount: Number(existing.investment_amount),
        financial_source_id: existing.financial_source_id,
    };
}

function UpdateInvestment({ existingDetails, refreshTableFunction }: UpdateInvestmentProps) {
    const [details, setDetails] = useState<CreateInvestment>(() =>
        toEditableInvestment(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateInvestment = {
                ...details,
                investment_amount: Number(details.investment_amount),
            };
            const res = await updateInvestment(existingDetails.id, payload);
            showSuccess(res.message || "Investment is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update investment"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <InvestmentFormFields
                investmentDetails={details}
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
                    onClick={() => setDetails(toEditableInvestment(existingDetails))}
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

export default UpdateInvestment;
