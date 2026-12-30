import axiosClient from "./axiosClient";
import type {
    CreateJournalEntry,
    UpdateJournalEntry,
    GetJournalEntryDetailsResponse,
    GetJournalEntryDropdownResponse,
    CreateJournalEntryResponse,
    UpdateJournalEntryStatusResponse,
    DeleteJournalEntryResponse,
} from "../Components/JournalEntries/Types";
import type { PaginationParams } from "./types";

export async function getJournalEntries(
    params?: PaginationParams
): Promise<GetJournalEntryDetailsResponse> {
    return axiosClient.get("/api/journal_entry/", { params });
}

export async function getJournalEntryDropdown(): Promise<GetJournalEntryDropdownResponse> {
    return axiosClient.get("/api/journal_entry/dropdown");
}

export async function getJournalEntryById(
    journalEntryId: string
): Promise<GetJournalEntryDetailsResponse> {
    return axiosClient.get(`/api/journal_entry/${journalEntryId}`);
}

export async function createJournalEntry(
    journalEntry: CreateJournalEntry
): Promise<CreateJournalEntryResponse> {
    return axiosClient.post("/api/journal_entry/", journalEntry);
}

export async function updateJournalEntry(
    journalEntryId: string,
    journalEntry: UpdateJournalEntry
): Promise<UpdateJournalEntryStatusResponse> {
    return axiosClient.patch(`/api/journal_entry/${journalEntryId}`, journalEntry);
}

export async function deleteJournalEntry(
    journalEntryId: string
): Promise<DeleteJournalEntryResponse> {
    return axiosClient.delete(`/api/journal_entry/${journalEntryId}`);
}
