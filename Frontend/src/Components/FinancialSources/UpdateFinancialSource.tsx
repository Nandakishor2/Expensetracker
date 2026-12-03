import { useState } from "react";
import Button from "../UI/Button";
import type { CreateFinancialSource, FinancialSourceDetails } from "./Types";
import FinancialSourceFormFields from "./FinancialSourceFormFields";
import { updateFinancialSource } from "../../API/financialSourceAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateFinancialSourceProps = {
    existingDetails: FinancialSourceDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableDetails(existing: FinancialSourceDetails): CreateFinancialSource {
    return {
        source_type: existing.source_type,
        is_active: existing.is_active,
        source_description: existing.source_description,
    };
}

function UpdateFinancialSource({
    existingDetails,
    refreshTableFunction,
}: UpdateFinancialSourceProps) {
    const [details, setDetails] = useState<CreateFinancialSource>(() =>
        toEditableDetails(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const res = await updateFinancialSource(existingDetails.id, details);
            showSuccess(res.message || "Financial source is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update financial source"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <FinancialSourceFormFields
                financialSourceDetails={details}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setDetails((prev) => ({
                        ...prev,
                        [name]: name === "is_active" ? value === "true" : value,
                    }));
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

export default UpdateFinancialSource;
