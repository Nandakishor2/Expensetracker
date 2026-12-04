import { useState } from "react";
import Button from "../UI/Button";
import type { CreateReceivable, ReceivableDetails } from "./Types";
import ReceivableFormFields from "./ReceivableFormFields";
import { updateReceivable } from "../../API/receivableAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";
import { formatToISTDateInput } from "../../Utils/dateUtils";

type UpdateReceivableProps = {
    existingDetails: ReceivableDetails;
    expenditureOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

function toEditableReceivable(existing: ReceivableDetails): CreateReceivable {
    return {
        person_name: existing.person_name,
        principle_amount: Number(existing.principle_amount),
        due_date: formatToISTDateInput(existing.due_date),
        recievable_status: existing.recievable_status,
        expenditure_id: existing.expenditure_id,
    };
}

function UpdateReceivable({
    existingDetails,
    expenditureOptions,
    refreshTableFunction,
}: UpdateReceivableProps) {
    const [details, setDetails] = useState<CreateReceivable>(() =>
        toEditableReceivable(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateReceivable = {
                ...details,
                principle_amount: Number(details.principle_amount),
                due_date: details.due_date
                    ? new Date(`${details.due_date}T00:00:00`).toISOString()
                    : null,
            };
            const res = await updateReceivable(existingDetails.id, payload);
            showSuccess(res.message || "Receivable is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update receivable"));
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
                    onClick={() => setDetails(toEditableReceivable(existingDetails))}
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

export default UpdateReceivable;
