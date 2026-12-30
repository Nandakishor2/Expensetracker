export type PostingDetails = {
    id: string;
    journal_entry_id: string;
    ledger_account_id: string;
    amount_minor: number;
    created_at: string;
    updated_at: string;
};

export type CreatePostingBase = {
    ledger_account_id: string;
    amount_minor: number;
};

export type CreatePosting = CreatePostingBase & {
    journal_entry_id: string;
};

export type CreateMultiplePosting = {
    postings: CreatePosting[];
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

export type CreateBulkPostingResponse = {
    message: string;
    status_code: number;
    postings: PostingDetails[];
};

export type UpdatePostingStatusResponse = CreatePostingResponse;

export type DeletePostingResponse = {
    message: string;
    status_code: number;
};
