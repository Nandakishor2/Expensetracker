import { useState } from "react";
import Button from "../UI/Button";
import type { CreateReceivable } from "./Types";
import ReceivableFormFields from "./ReceivableFormFields";
import { createReceivable } from "../../API/receivableAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddReceivableProps = {
    expenditureOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

const DEFAULT_RECEIVABLE_DETAILS: CreateReceivable = {
    person_name: "",
    principle_amount: 0,
    due_date: "",
    recievable_status: "OPEN",
    expenditure_id: "",
};

function AddReceivable({
    expenditureOptions,
    refreshTableFunction,
}: AddReceivableProps) {
    const [details, setDetails] = useState<CreateReceivable>(DEFAULT_RECEIVABLE_DETAILS);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateReceivable = {
                ...details,
                principle_amount: Number(details.principle_amount),
                due_date: details.due_date
                    ? new Date(`${details.due_date}T00:00:00`).toISOString()
                    : null,
            };
            const res = await createReceivable(payload);
            showSuccess(res.message || "Receivable created successfully.", 3000);
            setDetails(DEFAULT_RECEIVABLE_DETAILS);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create receivable"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <ReceivableFormFields
                receivableDetails={details}
                expenditureOptions={expenditureOptions}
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
                    onClick={() => setDetails(DEFAULT_RECEIVABLE_DETAILS)}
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

export default AddReceivable;
