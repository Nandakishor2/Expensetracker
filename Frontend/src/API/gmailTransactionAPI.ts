import axiosClient from "./axiosClient";
import type {
    CreateGmailTransaction,
    UpdateGmailTransaction,
    GetGmailTransactionDetailsResponse,
    CreateGmailTransactionResponse,
    UpdateGmailTransactionStatusResponse,
    DeleteGmailTransactionResponse,
} from "../Components/GmailTransactions/Types";
import type { PaginationParams } from "./types";

export async function getGmailTransactions(
    params?: PaginationParams
): Promise<GetGmailTransactionDetailsResponse> {
    return axiosClient.get("/api/gmail_transaction/", { params });
}

export async function getGmailTransactionById(
    gmailTransactionId: string
): Promise<GetGmailTransactionDetailsResponse> {
    return axiosClient.get(`/api/gmail_transaction/${gmailTransactionId}`);
}

export async function createGmailTransaction(
    gmailTransaction: CreateGmailTransaction
): Promise<CreateGmailTransactionResponse> {
    return axiosClient.post("/api/gmail_transaction/", gmailTransaction);
}

export async function updateGmailTransaction(
    gmailTransactionId: string,
    gmailTransaction: UpdateGmailTransaction
): Promise<UpdateGmailTransactionStatusResponse> {
    return axiosClient.patch(`/api/gmail_transaction/${gmailTransactionId}`, gmailTransaction);
}

export async function deleteGmailTransaction(
    gmailTransactionId: string
): Promise<DeleteGmailTransactionResponse> {
    return axiosClient.delete(`/api/gmail_transaction/${gmailTransactionId}`);
}
