export type TransactionDirection = "DEBIT" | "CREDIT";
export type PaymentMethod = "UPI" | "CARD" | "NEFT" | "IMPS";

export type RawTransactionDetails = {
    id: string;
    last_four: string;
    institution: string;
    to_raw: string;
    normalized_receiver: string;
    amount: number;
    currency_code: string;
    direction: TransactionDirection;
    payment_method: PaymentMethod;
    external_ref?: string | null;
    transaction_date: string;
    confidence: number;
    created_at: string;
    updated_at: string;
};

export type CreateRawTransaction = {
    last_four: string;
    institution: string;
    to_raw: string;
    normalized_receiver: string;
    amount: number;
    currency_code: string;
    direction: TransactionDirection;
    payment_method: PaymentMethod;
    external_ref?: string | null;
    transaction_date: string;
    confidence: number;
};

export type UpdateRawTransaction = Partial<CreateRawTransaction>;

export type GetRawTransactionDetailsResponse = {
    message: string;
    status_code: number;
    raw_transactions?: RawTransactionDetails[];
    raw_transaction?: RawTransactionDetails;
};

export type CreateRawTransactionResponse = {
    message: string;
    status_code: number;
    raw_transaction: RawTransactionDetails;
};

export type UpdateRawTransactionStatusResponse = CreateRawTransactionResponse;

export type DeleteRawTransactionResponse = {
    message: string;
    status_code: number;
};
