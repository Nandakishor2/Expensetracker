import axiosClient from "./axiosClient";
import type {
    CreateInvestment,
    UpdateInvestment,
    GetInvestmentDetailsResponse,
    CreateInvestmentResponse,
    UpdateInvestmentStatusResponse,
    DeleteInvestmentResponse,
} from "../Components/Investments/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getInvestments(
    params?: PaginationParams
): Promise<GetInvestmentDetailsResponse> {
    return axiosClient.get("/api/investment/", { params });
}

export async function getInvestmentById(
    investmentId: string
): Promise<GetInvestmentDetailsResponse> {
    return axiosClient.get(`/api/investment/${investmentId}`);
}

export async function createInvestment(
    investment: CreateInvestment
): Promise<CreateInvestmentResponse> {
    return axiosClient.post("/api/investment/", investment);
}

export async function updateInvestment(
    investmentId: string,
    investment: UpdateInvestment
): Promise<UpdateInvestmentStatusResponse> {
    return axiosClient.patch(`/api/investment/${investmentId}`, investment);
}

export async function deleteInvestment(
    investmentId: string
): Promise<DeleteInvestmentResponse> {
    return axiosClient.delete(`/api/investment/${investmentId}`);
}
