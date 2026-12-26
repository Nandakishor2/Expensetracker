import axios, { AxiosError } from "axios";

declare module "axios" {
    export interface AxiosInstance {
        request<T = unknown, R = T>(config: import("axios").AxiosRequestConfig): Promise<R>;
        get<T = unknown, R = T>(url: string, config?: import("axios").AxiosRequestConfig): Promise<R>;
        delete<T = unknown, R = T>(url: string, config?: import("axios").AxiosRequestConfig): Promise<R>;
        head<T = unknown, R = T>(url: string, config?: import("axios").AxiosRequestConfig): Promise<R>;
        options<T = unknown, R = T>(url: string, config?: import("axios").AxiosRequestConfig): Promise<R>;
        post<T = unknown, R = T>(url: string, data?: unknown, config?: import("axios").AxiosRequestConfig): Promise<R>;
        put<T = unknown, R = T>(url: string, data?: unknown, config?: import("axios").AxiosRequestConfig): Promise<R>;
        patch<T = unknown, R = T>(url: string, data?: unknown, config?: import("axios").AxiosRequestConfig): Promise<R>;
    }
}

const baseURL = import.meta.env.VITE_API_BASE_URL;
if (!baseURL) {
    throw new Error("VITE_API_BASE_URL is not configured in the .env file.");
}

const axiosClient = axios.create({
    baseURL,
    timeout: 10000,
    headers: {
        "Content-Type": "application/json",
    },
});

axiosClient.interceptors.response.use(
    (response) => {
        return response.data;
    },
    (error: AxiosError<{ message?: string; detail?: string | Array<{ msg?: string }> }>) => {
        let errorMessage = "An Unexpected error Occoured";
        const statusCode = error.response?.status;

        if (error.response) {
            const data = error.response.data;
            if (data?.message) {
                errorMessage = data.message;
            } else if (Array.isArray(data?.detail) && data.detail.length > 0) {
                errorMessage =
                    data.detail.map((d) => d.msg).filter(Boolean).join(", ") ||
                    `Error: ${error.response.statusText}`;
            } else if (typeof data?.detail === "string") {
                errorMessage = data.detail;
            } else {
                errorMessage = `Error: ${error.response.statusText}`;
            }
        } else if (error.request) {
            errorMessage = "Unable to connect to server. Please check your internet connection.";
        }

        return Promise.reject({ message: errorMessage, statusCode });
    }
);

export default axiosClient;
