import { useState } from "react";
import Button from "../UI/Button";
import type { CreateTransactionApplication, TransactionApplicationDetails } from "./Types";
import ApplicationFormFields from "./ApplicationFormFields";
import { updateApplication } from "../../API/applicationAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateApplicationProps = {
    existingDetails: TransactionApplicationDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableApplication(
    existing: TransactionApplicationDetails
): CreateTransactionApplication {
    return {
        app_name: existing.app_name || "",
    };
}

function UpdateApplication({ existingDetails, refreshTableFunction }: UpdateApplicationProps) {
    const [details, setDetails] = useState<CreateTransactionApplication>(() =>
        toEditableApplication(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const res = await updateApplication(existingDetails.id, details);
            showSuccess(res.message || "Application is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update application"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <ApplicationFormFields
                applicationDetails={details}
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
                    onClick={() => setDetails(toEditableApplication(existingDetails))}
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

export default UpdateApplication;
