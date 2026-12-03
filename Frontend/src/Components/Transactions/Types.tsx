export type TransactionType =
    | "INCOME"
    | "EXPENSE"
    | "TRANSFER"
    | "REFUND"
    | "LOAN_DISBURSEMENT"
    | "LOAN_REPAYMENT"
    | "FEE"
    | "INTEREST";

export type TransactionDetails = {
    id: string;
    transaction_type: TransactionType;
    transaction_amount: number;
    financial_source_id: string;
    application_id: string;
    created_at: string;
    updated_at: string;
};

export type CreateTransaction = {
    transaction_type: TransactionType;
    transaction_amount: number;
    financial_source_id: string;
    application_id: string;
};

export type CreateMultipleTransaction = {
    transaction_list: CreateTransaction[];
};

export type UpdateTransaction = Partial<CreateTransaction>;

export type GetTransactionDetailsResponse = {
    message: string;
    status_code: number;
    transactions?: TransactionDetails[];
    transaction?: TransactionDetails;
};

export type CreateTransactionResponse = {
    message: string;
    status_code: number;
    transaction: TransactionDetails;
};

export type CreateMultipleTransactionResponse = {
    message: string;
    status_code: number;
    transactions: TransactionDetails[];
};

export type UpdateTransactionStatusResponse = CreateTransactionResponse;

export type DeleteTransactionResponse = {
    message: string;
    status_code: number;
};
