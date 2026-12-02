import axiosClient from "./axiosClient";
import type {
    CreateTransactionApplication,
    UpdateTransactionApplication,
    GetTransactionApplicationDetailsResponse,
    CreateTransactionApplicationResponse,
    UpdateTransactionApplicationStatusResponse,
    DeleteTransactionApplicationResponse,
} from "../Components/Applications/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getApplications(params?: PaginationParams): Promise<GetTransactionApplicationDetailsResponse> {
    return axiosClient.get("/api/application/", { params });
}

export async function getApplicationById(applicationId: string): Promise<GetTransactionApplicationDetailsResponse> {
    return axiosClient.get(`/api/application/${applicationId}`);
}

export async function createApplication(
    application: CreateTransactionApplication
): Promise<CreateTransactionApplicationResponse> {
    return axiosClient.post("/api/application/", application);
}

export async function updateApplication(
    applicationId: string,
    application: UpdateTransactionApplication
): Promise<UpdateTransactionApplicationStatusResponse> {
    return axiosClient.patch(`/api/application/${applicationId}`, application);
}

export async function deleteApplication(applicationId: string): Promise<DeleteTransactionApplicationResponse> {
    return axiosClient.delete(`/api/application/${applicationId}`);
}
