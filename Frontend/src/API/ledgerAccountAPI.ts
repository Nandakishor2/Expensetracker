import axiosClient from "./axiosClient";
import type {
    CreateLedgerAccount,
    UpdateLedgerAccount,
    GetLedgerAccountDetailsResponse,
    GetLedgerAccountDropdownResponse,
    CreateLedgerAccountResponse,
    UpdateLedgerAccountStatusResponse,
    DeleteLedgerAccountResponse,
} from "../Components/LedgerAccounts/Types";
import type { PaginationParams } from "./types";

export async function getLedgerAccounts(
    params?: PaginationParams
): Promise<GetLedgerAccountDetailsResponse> {
    return axiosClient.get("/api/ledger_account/", { params });
}

export async function getLedgerAccountDropdown(): Promise<GetLedgerAccountDropdownResponse> {
    return axiosClient.get("/api/ledger_account/dropdown");
}

export async function getLedgerAccountById(
    ledgerAccountId: string
): Promise<GetLedgerAccountDetailsResponse> {
    return axiosClient.get(`/api/ledger_account/${ledgerAccountId}`);
}

export async function createLedgerAccount(
    ledgerAccount: CreateLedgerAccount
): Promise<CreateLedgerAccountResponse> {
    return axiosClient.post("/api/ledger_account/", ledgerAccount);
}

export async function updateLedgerAccount(
    ledgerAccountId: string,
    ledgerAccount: UpdateLedgerAccount
): Promise<UpdateLedgerAccountStatusResponse> {
    return axiosClient.patch(`/api/ledger_account/${ledgerAccountId}`, ledgerAccount);
}

export async function deleteLedgerAccount(
    ledgerAccountId: string
): Promise<DeleteLedgerAccountResponse> {
    return axiosClient.delete(`/api/ledger_account/${ledgerAccountId}`);
}
