import axiosClient from "./axiosClient";

export type HealthResponse = {
    status: string;
};

export async function getHealthStatus(): Promise<HealthResponse> {
    return axiosClient.get("/health");
}
