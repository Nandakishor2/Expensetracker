import axiosClient from "./axiosClient";
import type {
    CreateTransaction,
    CreateMultipleTransaction,
    UpdateTransaction,
    GetTransactionDetailsResponse,
    CreateTransactionResponse,
    CreateMultipleTransactionResponse,
    UpdateTransactionStatusResponse,
    DeleteTransactionResponse,
} from "../Components/Transactions/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getTransactions(
    params?: PaginationParams
): Promise<GetTransactionDetailsResponse> {
    return axiosClient.get("/api/transaction/", { params });
}

export async function getTransactionById(
    transactionId: string
): Promise<GetTransactionDetailsResponse> {
    return axiosClient.get(`/api/transaction/${transactionId}`);
}

export async function createTransaction(
    transaction: CreateTransaction
): Promise<CreateTransactionResponse> {
    return axiosClient.post("/api/transaction/", transaction);
}

export async function createMultipleTransactions(
    payload: CreateMultipleTransaction
): Promise<CreateMultipleTransactionResponse> {
    return axiosClient.post("/api/transaction/multiple", payload);
}

export async function updateTransaction(
    transactionId: string,
    transaction: UpdateTransaction
): Promise<UpdateTransactionStatusResponse> {
    return axiosClient.patch(`/api/transaction/${transactionId}`, transaction);
}

export async function deleteTransaction(
    transactionId: string
): Promise<DeleteTransactionResponse> {
    return axiosClient.delete(`/api/transaction/${transactionId}`);
}
