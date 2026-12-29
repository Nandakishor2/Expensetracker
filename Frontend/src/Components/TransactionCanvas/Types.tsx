export type Type_Posting = {
    id: string;
    journal_entry_id: string;
    ledger_account_id: string;
    amount_minor: bigint;
};

export type Type_Ledger_Account = {
    id: string;
    ledger_classification: string;
    name: string;
};

export type Type_Counter_Parties = {
    id: string;
    name: string;
};

export type Type_Journal_Entry = {
    id: string;
    effective_date: Date;
    payment_method: string;
    application: string;
    description: string;
};

export type Type_Posting_Table = {
    chk_box: boolean;
    ledger_account_name: string;
    ledger_classification: string;
    amount: bigint;
};
