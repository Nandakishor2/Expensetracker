export type PostingDetails = {
    id: string;
    journal_entry_id: string;
    ledger_account_id: string;
    amount_minor: number;
    application_used: string;
    created_at: string;
    updated_at: string;
};

export type CreatePosting = {
    journal_entry_id: string;
    ledger_account_id: string;
    amount_minor: number;
    application_used: string;
};

export type UpdatePosting = Partial<CreatePosting>;

export type GetPostingDetailsResponse = {
    message: string;
    status_code: number;
    postings?: PostingDetails[];
    posting?: PostingDetails;
};

export type CreatePostingResponse = {
    message: string;
    status_code: number;
    posting: PostingDetails;
};

export type UpdatePostingStatusResponse = CreatePostingResponse;

export type DeletePostingResponse = {
    message: string;
    status_code: number;
};
