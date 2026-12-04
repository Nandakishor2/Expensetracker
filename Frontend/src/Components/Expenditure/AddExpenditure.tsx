import { useState } from "react";
import Button from "../UI/Button";
import type { CreateExpenditure } from "./Types";
import ExpenditureFormFields from "./ExpenditureFormFields";
import { createExpenditure } from "../../API/expenditureAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddExpenditureProps = {
    refreshTableFunction: () => Promise<void>;
};

const DEFAULT_EXPENDITURE_DETAILS: CreateExpenditure = {
    expenditure_category: "",
    expenditure_description: "",
    is_recurring: false,
    is_active: true,
};

function AddExpenditure({ refreshTableFunction }: AddExpenditureProps) {
    const [details, setDetails] = useState<CreateExpenditure>(DEFAULT_EXPENDITURE_DETAILS);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const res = await createExpenditure(details);
            showSuccess(res.message || "Expenditure created successfully.", 3000);
            setDetails(DEFAULT_EXPENDITURE_DETAILS);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create expenditure"));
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
                    onClick={() => setDetails(DEFAULT_EXPENDITURE_DETAILS)}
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

export default AddExpenditure;
