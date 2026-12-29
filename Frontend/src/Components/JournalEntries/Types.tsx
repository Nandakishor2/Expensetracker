import type { Application, PaymentMethod } from "../RawTransactions/Types";
import type { CreatePostingBase, PostingDetails } from "../Postings/Types";

export type JournalEntryDropdownItem = {
    id: string;
    name: string;
};

export type JournalEntryDetails = {
    id: string;
    effective_date: string;
    counter_party_id?: string | null;
    payment_method: PaymentMethod;
    application: Application;
    description: string;
    reference_id?: string | null;
    meta_data?: Record<string, unknown> | null;
    created_at: string;
    updated_at: string;
};

export type CreateJournalEntry = {
    effective_date: string;
    counter_party_id?: string | null;
    payment_method: PaymentMethod;
    application: Application;
    description: string;
    reference_id?: string | null;
    meta_data?: Record<string, unknown> | null;
    postings: CreatePostingBase[];
};

export type UpdateJournalEntry = Partial<Omit<CreateJournalEntry, "postings">>;

export type GetJournalEntryDetailsResponse = {
    message: string;
    status_code: number;
    journal_entries?: JournalEntryDetails[];
    journal_entry?: JournalEntryDetails;
};

export type GetJournalEntryDropdownResponse = {
    message: string;
    status_code: number;
    journal_entries: JournalEntryDropdownItem[];
};

export type CreateJournalEntryResponse = {
    message: string;
    status_code: number;
    journal_entry: JournalEntryDetails;
    postings?: PostingDetails[];
};

export type UpdateJournalEntryStatusResponse = CreateJournalEntryResponse;

export type DeleteJournalEntryResponse = {
    message: string;
    status_code: number;
};
