import axiosClient from "./axiosClient";
import type {
    CreateExpenditure,
    UpdateExpenditure,
    GetExpenditureDetailsResponse,
    CreateExpenditureResponse,
    UpdateExpenditureStatusResponse,
    DeleteExpenditureResponse,
} from "../Components/Expenditure/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getExpenditures(
    params?: PaginationParams
): Promise<GetExpenditureDetailsResponse> {
    return axiosClient.get("/api/expenditure/", { params });
}

export async function getExpenditureById(
    expenditureId: string
): Promise<GetExpenditureDetailsResponse> {
    return axiosClient.get(`/api/expenditure/${expenditureId}`);
}

export async function createExpenditure(
    expenditure: Omit<CreateExpenditure, "expenditure_category"> & {
        expenditure_category: string;
    }
): Promise<CreateExpenditureResponse> {
    return axiosClient.post("/api/expenditure/", expenditure);
}

export async function updateExpenditure(
    expenditureId: string,
    expenditure: UpdateExpenditure
): Promise<UpdateExpenditureStatusResponse> {
    return axiosClient.patch(`/api/expenditure/${expenditureId}`, expenditure);
}

export async function deleteExpenditure(
    expenditureId: string
): Promise<DeleteExpenditureResponse> {
    return axiosClient.delete(`/api/expenditure/${expenditureId}`);
}
