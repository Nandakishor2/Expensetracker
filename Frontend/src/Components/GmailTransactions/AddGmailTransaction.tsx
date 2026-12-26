import { useState } from "react";
import Button from "../UI/Button";
import type { CreateGmailTransaction } from "./Types";
import GmailTransactionFormFields from "./GmailTransactionFormFields";
import { createGmailTransaction } from "../../API/gmailTransactionAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddGmailTransactionProps = {
    refreshTableFunction: () => Promise<void>;
};

const DEFAULT_DETAILS: CreateGmailTransaction = {
    gmail_thread_id: "",
    gmail_history_id: "",
    gmail_subject: "",
    gmail_html_raw: "",
    gmail_message_snippet: "",
    email_sender: "",
};

function AddGmailTransaction({ refreshTableFunction }: AddGmailTransactionProps) {
    const [details, setDetails] = useState<CreateGmailTransaction>(DEFAULT_DETAILS);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const res = await createGmailTransaction(details);
            showSuccess(res.message || "Gmail transaction created successfully.", 3000);
            setDetails(DEFAULT_DETAILS);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create gmail transaction"));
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

export default AddGmailTransaction;
