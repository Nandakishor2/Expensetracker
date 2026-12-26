import axiosClient from "./axiosClient";
import type {
    CreateRawTransaction,
    UpdateRawTransaction,
    GetRawTransactionDetailsResponse,
    CreateRawTransactionResponse,
    UpdateRawTransactionStatusResponse,
    DeleteRawTransactionResponse,
} from "../Components/RawTransactions/Types";
import type { PaginationParams } from "./types";

export async function getRawTransactions(
    params?: PaginationParams
): Promise<GetRawTransactionDetailsResponse> {
    return axiosClient.get("/api/raw_transaction/", { params });
}

export async function getRawTransactionById(
    rawTransactionId: string
): Promise<GetRawTransactionDetailsResponse> {
    return axiosClient.get(`/api/raw_transaction/${rawTransactionId}`);
}

export async function createRawTransaction(
    rawTransaction: CreateRawTransaction
): Promise<CreateRawTransactionResponse> {
    return axiosClient.post("/api/raw_transaction/", rawTransaction);
}

export async function updateRawTransaction(
    rawTransactionId: string,
    rawTransaction: UpdateRawTransaction
): Promise<UpdateRawTransactionStatusResponse> {
    return axiosClient.patch(`/api/raw_transaction/${rawTransactionId}`, rawTransaction);
}

export async function deleteRawTransaction(
    rawTransactionId: string
): Promise<DeleteRawTransactionResponse> {
    return axiosClient.delete(`/api/raw_transaction/${rawTransactionId}`);
}
