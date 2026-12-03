export type TransactionApplicationDetails = {
    id: string;
    app_name?: string | null;
    created_at: string;
    updated_at: string;
};

export type CreateTransactionApplication = {
    app_name: string;
};

export type UpdateTransactionApplication = {
    app_name?: string;
};

export type GetTransactionApplicationDetailsResponse = {
    message: string;
    status_code: number;
    transaction_applications?: TransactionApplicationDetails[];
    transaction_application?: TransactionApplicationDetails;
};

export type CreateTransactionApplicationResponse = {
    message: string;
    status_code: number;
    transaction_application: TransactionApplicationDetails;
};

export type UpdateTransactionApplicationStatusResponse = CreateTransactionApplicationResponse;

export type DeleteTransactionApplicationResponse = {
    message: string;
    status_code: number;
};
