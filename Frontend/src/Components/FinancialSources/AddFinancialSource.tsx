import { useState } from "react";
import Button from "../UI/Button";
import type { CreateFinancialSource } from "./Types";
import FinancialSourceFormFields from "./FinancialSourceFormFields";
import { createFinancialSource } from "../../API/financialSourceAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddFinancialSourceProps = {
    refreshTableFunction: () => Promise<void>;
};

function AddFinancialSource({ refreshTableFunction }: AddFinancialSourceProps) {
    const defaultDetails: CreateFinancialSource = {
        source_type: "Savings",
        is_active: true,
        source_description: "",
    };

    const [details, setDetails] = useState<CreateFinancialSource>(defaultDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const res = await createFinancialSource(details);
            showSuccess(res.message || "Financial source created successfully.", 3000);
            setDetails(defaultDetails);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create financial source"));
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

export default AddFinancialSource;
