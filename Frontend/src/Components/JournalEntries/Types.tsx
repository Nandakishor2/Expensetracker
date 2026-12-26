import type { PaymentMethod } from "../RawTransactions/Types";

export type JournalEntryDetails = {
    id: string;
    effective_date: string;
    counter_party_id?: string | null;
    payment_method: PaymentMethod;
    reference_id?: string | null;
    meta_data?: Record<string, unknown> | null;
    created_at: string;
    updated_at: string;
};

export type CreateJournalEntry = {
    effective_date: string;
    counter_party_id?: string | null;
    payment_method: PaymentMethod;
    reference_id?: string | null;
    meta_data?: Record<string, unknown> | null;
};

export type UpdateJournalEntry = Partial<CreateJournalEntry>;

export type GetJournalEntryDetailsResponse = {
    message: string;
    status_code: number;
    journal_entries?: JournalEntryDetails[];
    journal_entry?: JournalEntryDetails;
};

export type CreateJournalEntryResponse = {
    message: string;
    status_code: number;
    journal_entry: JournalEntryDetails;
};

export type UpdateJournalEntryStatusResponse = CreateJournalEntryResponse;

export type DeleteJournalEntryResponse = {
    message: string;
    status_code: number;
};
