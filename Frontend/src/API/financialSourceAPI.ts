import axiosClient from "./axiosClient";
import type {
    CreateFinancialSource,
    UpdateFinancialSource,
    GetFinancialSourceDetailsResponse,
    CreateFinancialSourceResponse,
    UpdateFinancialSourceStatusResponse,
    DeleteFinancialSourceResponse,
} from "../Components/FinancialSources/Types";

export type PaginationParams = {
    page?: number;
    limit?: number;
};

export async function getFinancialSources(params?: PaginationParams): Promise<GetFinancialSourceDetailsResponse> {
    return axiosClient.get("/api/financial_source/", { params });
}

export async function getFinancialSourceById(financialSourceId: string): Promise<GetFinancialSourceDetailsResponse> {
    return axiosClient.get(`/api/financial_source/${financialSourceId}`);
}

export async function createFinancialSource(financialSource: CreateFinancialSource): Promise<CreateFinancialSourceResponse> {
    return axiosClient.post("/api/financial_source/", financialSource);
}

export async function updateFinancialSource(
    financialSourceId: string,
    financialSource: UpdateFinancialSource
): Promise<UpdateFinancialSourceStatusResponse> {
    return axiosClient.patch(`/api/financial_source/${financialSourceId}`, financialSource);
}

export async function deleteFinancialSource(financialSourceId: string): Promise<DeleteFinancialSourceResponse> {
    return axiosClient.delete(`/api/financial_source/${financialSourceId}`);
}
