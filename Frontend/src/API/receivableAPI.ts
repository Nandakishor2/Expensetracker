import axiosClient from "./axiosClient";
import type {
    CreateReceivable,
    UpdateReceivable,
    GetReceivableDetailsResponse,
    CreateReceivableResponse,
    UpdateReceivableStatusResponse,
    DeleteReceivableResponse,
} from "../Components/Receivables/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getReceivables(
    params?: PaginationParams
): Promise<GetReceivableDetailsResponse> {
    return axiosClient.get("/api/receivable/", { params });
}

export async function getReceivableById(
    receivableId: string
): Promise<GetReceivableDetailsResponse> {
    return axiosClient.get(`/api/receivable/${receivableId}`);
}

export async function createReceivable(
    receivable: CreateReceivable
): Promise<CreateReceivableResponse> {
    return axiosClient.post("/api/receivable/", receivable);
}

export async function updateReceivable(
    receivableId: string,
    receivable: UpdateReceivable
): Promise<UpdateReceivableStatusResponse> {
    return axiosClient.patch(`/api/receivable/${receivableId}`, receivable);
}

export async function deleteReceivable(
    receivableId: string
): Promise<DeleteReceivableResponse> {
    return axiosClient.delete(`/api/receivable/${receivableId}`);
}
