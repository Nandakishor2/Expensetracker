export type LedgerClassification =
    | "ASSET"
    | "LIABILITY"
    | "EXPENSE"
    | "INCOME"
    | "EQUITY";

export type LedgerAccountDetails = {
    id: string;
    ledger_classification: LedgerClassification;
    name: string;
    currency_code: string;
    is_active: boolean;
    created_at: string;
    updated_at: string;
};

export type CreateLedgerAccount = {
    ledger_classification: LedgerClassification;
    name: string;
    currency_code: string;
    is_active: boolean;
};

export type UpdateLedgerAccount = Partial<CreateLedgerAccount>;

export type LedgerAccountDropdownItem = {
    id: string;
    name: string;
};

export type GetLedgerAccountDetailsResponse = {
    message: string;
    status_code: number;
    ledger_accounts?: LedgerAccountDetails[];
    ledger_account?: LedgerAccountDetails;
};

export type GetLedgerAccountDropdownResponse = {
    message: string;
    status_code: number;
    ledger_accounts: LedgerAccountDropdownItem[];
};

export type CreateLedgerAccountResponse = {
    message: string;
    status_code: number;
    ledger_account: LedgerAccountDetails;
};

export type UpdateLedgerAccountStatusResponse = CreateLedgerAccountResponse;

export type DeleteLedgerAccountResponse = {
    message: string;
    status_code: number;
};
