export type AccountDetails = {
    id: string;
    account_number: string;
    ifscCode: string;
    bankName: string;
    closingBalance: number;
    financial_source_id: string;
    created_at: string;
    updated_at: string;
};

export type CreateAccount = {
    account_number: string;
    ifscCode: string;
    bankName: string;
    closingBalance: number;
    financial_source_id: string;
};

export type UpdateAccount = Partial<CreateAccount>;

export type GetAccountDetailsResponse = {
    message: string;
    status_code: number;
    accounts?: AccountDetails[];
    account?: AccountDetails;
};

export type CreateAccountResponse = {
    message: string;
    status_code: number;
    account: AccountDetails;
};

export type UpdateAccountStatusResponse = CreateAccountResponse;

export type DeleteAccountResponse = {
    message: string;
    status_code: number;
};
