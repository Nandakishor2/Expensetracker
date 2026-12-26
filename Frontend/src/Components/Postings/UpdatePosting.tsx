import { useState } from "react";
import Button from "../UI/Button";
import type { CreatePosting, PostingDetails } from "./Types";
import PostingFormFields from "./PostingFormFields";
import { updatePosting } from "../../API/postingAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdatePostingProps = {
    existingDetails: PostingDetails;
    journalEntryOptions: Record<string, string>;
    ledgerAccountOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

function toEditableDetails(existing: PostingDetails): CreatePosting {
    return {
        journal_entry_id: existing.journal_entry_id,
        ledger_account_id: existing.ledger_account_id,
        amount_minor: Number(existing.amount_minor),
        application_used: existing.application_used,
    };
}

function UpdatePosting({
    existingDetails,
    journalEntryOptions,
    ledgerAccountOptions,
    refreshTableFunction,
}: UpdatePostingProps) {
    const [details, setDetails] = useState<CreatePosting>(() =>
        toEditableDetails(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreatePosting = {
                ...details,
                amount_minor: Math.trunc(Number(details.amount_minor)),
            };
            const res = await updatePosting(existingDetails.id, payload);
            showSuccess(res.message || "Posting is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update posting"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <PostingFormFields
                postingDetails={details}
                journalEntryOptions={journalEntryOptions}
                ledgerAccountOptions={ledgerAccountOptions}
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

export default UpdatePosting;
