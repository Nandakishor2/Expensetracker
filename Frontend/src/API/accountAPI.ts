import axiosClient from "./axiosClient";
import type {
    CreateAccount,
    UpdateAccount,
    GetAccountDetailsResponse,
    CreateAccountResponse,
    UpdateAccountStatusResponse,
    DeleteAccountResponse,
} from "../Components/Accounts/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getAccountDetails(params?: PaginationParams): Promise<GetAccountDetailsResponse> {
    return axiosClient.get("/api/account/", { params });
}

export async function getAccountById(accountId: string): Promise<GetAccountDetailsResponse> {
    return axiosClient.get(`/api/account/${accountId}`);
}

export async function createAccount(accountDetails: CreateAccount): Promise<CreateAccountResponse> {
    return axiosClient.post("/api/account/", accountDetails);
}

export async function updateAccountDetails(
    accountId: string,
    accountDetails: UpdateAccount
): Promise<UpdateAccountStatusResponse> {
    return axiosClient.patch(`/api/account/${accountId}`, accountDetails);
}

export async function deleteAccountDetails(accountId: string): Promise<DeleteAccountResponse> {
    return axiosClient.delete(`/api/account/${accountId}`);
}
