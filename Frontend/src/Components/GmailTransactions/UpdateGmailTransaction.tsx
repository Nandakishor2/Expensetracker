import { useState } from "react";
import Button from "../UI/Button";
import type { CreateGmailTransaction, GmailTransactionDetails } from "./Types";
import GmailTransactionFormFields from "./GmailTransactionFormFields";
import { updateGmailTransaction } from "../../API/gmailTransactionAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateGmailTransactionProps = {
    existingDetails: GmailTransactionDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableDetails(existing: GmailTransactionDetails): CreateGmailTransaction {
    return {
        gmail_thread_id: existing.gmail_thread_id,
        gmail_history_id: existing.gmail_history_id,
        gmail_subject: existing.gmail_subject,
        gmail_html_raw: existing.gmail_html_raw,
        gmail_message_snippet: existing.gmail_message_snippet,
        email_sender: existing.email_sender,
    };
}

function UpdateGmailTransaction({
    existingDetails,
    refreshTableFunction,
}: UpdateGmailTransactionProps) {
    const [details, setDetails] = useState<CreateGmailTransaction>(() =>
        toEditableDetails(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const res = await updateGmailTransaction(existingDetails.id, details);
            showSuccess(res.message || "Gmail transaction is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update gmail transaction"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <GmailTransactionFormFields
                gmailTransactionDetails={details}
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

export default UpdateGmailTransaction;
