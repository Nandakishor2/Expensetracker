import { useState } from "react";
import Button from "../UI/Button";
import type { CreateExpenditure, ExpenditureDetails, UpdateExpenditure } from "./Types";
import ExpenditureFormFields from "./ExpenditureFormFields";
import { updateExpenditure } from "../../API/expenditureAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateExpenditureProps = {
    existingDetails: ExpenditureDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableExpenditure(existing: ExpenditureDetails): CreateExpenditure {
    return {
        expenditure_category: existing.expenditure_category,
        expenditure_description: existing.expenditure_description,
        is_recurring: existing.is_recurring,
        is_active: existing.is_active,
    };
}

function UpdateExpenditureComponent({
    existingDetails,
    refreshTableFunction,
}: UpdateExpenditureProps) {
    const [details, setDetails] = useState<CreateExpenditure>(() =>
        toEditableExpenditure(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: UpdateExpenditure = {
                expenditure_category: details.expenditure_category || undefined,
                expenditure_description: details.expenditure_description,
                is_recurring: details.is_recurring,
                is_active: details.is_active,
            };
            const res = await updateExpenditure(existingDetails.id, payload);
            showSuccess(res.message || "Expenditure is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update expenditure"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <ExpenditureFormFields
                expenditureDetails={details}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setDetails((prev) => ({
                        ...prev,
                        [name]:
                            name === "is_active" || name === "is_recurring"
                                ? value === "true"
                                : value,
                    }));
                }}
            />

            <div className="sm:col-span-9"></div>
            <div className="sm:col-span-3 flex gap-2 justify-end-safe">
                <Button
                    type="button"
                    variant="ghost"
                    onClick={() => setDetails(toEditableExpenditure(existingDetails))}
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

export default UpdateExpenditureComponent;
