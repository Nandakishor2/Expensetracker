import { useState } from "react";
import Button from "../UI/Button";
import type { CreatePosting } from "./Types";
import PostingFormFields from "./PostingFormFields";
import { createPosting } from "../../API/postingAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddPostingProps = {
    journalEntryOptions: Record<string, string>;
    ledgerAccountOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

const DEFAULT_DETAILS: CreatePosting = {
    journal_entry_id: "",
    ledger_account_id: "",
    amount_minor: 0,
    application_used: "",
};

function AddPosting({
    journalEntryOptions,
    ledgerAccountOptions,
    refreshTableFunction,
}: AddPostingProps) {
    const [details, setDetails] = useState<CreatePosting>(DEFAULT_DETAILS);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreatePosting = {
                ...details,
                amount_minor: Math.trunc(Number(details.amount_minor)),
            };
            const res = await createPosting(payload);
            showSuccess(res.message || "Posting created successfully.", 3000);
            setDetails(DEFAULT_DETAILS);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create posting"));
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
                    onClick={() => setDetails(DEFAULT_DETAILS)}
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

export default AddPosting;
