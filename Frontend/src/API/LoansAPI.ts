import axiosClient from "./axiosClient";
import type {
    CreateLoan,
    UpdateLoan,
    GetLoanDetailsResponse,
    CreateLoanResponse,
    UpdateLoanStatusResponse,
    DeleteLoanResponse,
} from "../Components/Loans/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getLoanDetails(params?: PaginationParams): Promise<GetLoanDetailsResponse> {
    return axiosClient.get("/api/loan/", { params });
}

export async function getLoanById(loanId: string): Promise<GetLoanDetailsResponse> {
    return axiosClient.get(`/api/loan/${loanId}`);
}

export async function createLoanDetails(loanDetails: CreateLoan): Promise<CreateLoanResponse> {
    return axiosClient.post("/api/loan/", loanDetails);
}

export async function updateLoanDetails(
    loanId: string,
    loanDetails: UpdateLoan
): Promise<UpdateLoanStatusResponse> {
    return axiosClient.patch(`/api/loan/${loanId}`, loanDetails);
}

export async function deleteLoanDetails(loanId: string): Promise<DeleteLoanResponse> {
    return axiosClient.delete(`/api/loan/${loanId}`);
}
