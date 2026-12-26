import type { ChangeEvent } from "react";
import TextGroup from "../Forms/TextGroup";
import type { CreateGmailTransaction } from "./Types";

type GmailTransactionFormFieldsProps = {
    gmailTransactionDetails: CreateGmailTransaction;
    onChange: (e: ChangeEvent<HTMLInputElement>) => void;
};

function GmailTransactionFormFields({
    gmailTransactionDetails,
    onChange,
}: GmailTransactionFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtGmailThreadId"
                    name="gmail_thread_id"
                    labelName="GMAIL THREAD ID"
                    value={gmailTransactionDetails.gmail_thread_id}
                    placeholder="Thread ID"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtGmailHistoryId"
                    name="gmail_history_id"
                    labelName="GMAIL HISTORY ID"
                    value={gmailTransactionDetails.gmail_history_id}
                    placeholder="History ID"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtEmailSender"
                    name="email_sender"
                    labelName="EMAIL SENDER"
                    value={gmailTransactionDetails.email_sender}
                    placeholder="Sender email address"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtGmailSubject"
                    name="gmail_subject"
                    labelName="GMAIL SUBJECT"
                    value={gmailTransactionDetails.gmail_subject}
                    placeholder="Email subject"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtGmailMessageSnippet"
                    name="gmail_message_snippet"
                    labelName="MESSAGE SNIPPET"
                    value={gmailTransactionDetails.gmail_message_snippet}
                    placeholder="Email text snippet"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtGmailHtmlRaw"
                    name="gmail_html_raw"
                    labelName="RAW HTML"
                    value={gmailTransactionDetails.gmail_html_raw}
                    placeholder="Raw HTML content"
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default GmailTransactionFormFields;
