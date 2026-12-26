export type OutboxProcessStatus =
    | "PENDING"
    | "QUEUED"
    | "PROCESSING"
    | "RETRY"
    | "COMPLETED"
    | "IGNORED"
    | "FAILED";

export type GmailTransactionDetails = {
    id: string;
    gmail_thread_id: string;
    gmail_history_id: string;
    gmail_subject: string;
    gmail_html_raw: string;
    gmail_message_snippet: string;
    email_sender: string;
    created_at: string;
    updated_at: string;
};

export type CreateGmailTransaction = {
    gmail_thread_id: string;
    gmail_history_id: string;
    gmail_subject: string;
    gmail_html_raw: string;
    gmail_message_snippet: string;
    email_sender: string;
};

export type UpdateGmailTransaction = Partial<CreateGmailTransaction>;

export type GetGmailTransactionDetailsResponse = {
    message: string;
    status_code: number;
    gmail_transactions?: GmailTransactionDetails[];
    gmail_transaction?: GmailTransactionDetails;
};

export type CreateGmailTransactionResponse = {
    message: string;
    status_code: number;
    gmail_transaction: GmailTransactionDetails;
};

export type UpdateGmailTransactionStatusResponse = CreateGmailTransactionResponse;

export type DeleteGmailTransactionResponse = {
    message: string;
    status_code: number;
};
