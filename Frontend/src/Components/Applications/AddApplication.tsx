import { useState } from "react";
import Button from "../UI/Button";
import type { CreateTransactionApplication } from "./Types";
import ApplicationFormFields from "./ApplicationFormFields";
import { createApplication } from "../../API/applicationAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddApplicationProps = {
    refreshTableFunction: () => Promise<void>;
};

function AddApplication({ refreshTableFunction }: AddApplicationProps) {
    const defaultDetails: CreateTransactionApplication = {
        app_name: "",
    };

    const [details, setDetails] = useState<CreateTransactionApplication>(defaultDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const res = await createApplication(details);
            showSuccess(res.message || "Application created successfully.", 3000);
            setDetails(defaultDetails);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create application"));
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
                    onClick={() => setDetails(defaultDetails)}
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

export default AddApplication;
