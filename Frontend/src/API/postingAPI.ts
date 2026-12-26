import axiosClient from "./axiosClient";
import type {
    CreatePosting,
    UpdatePosting,
    GetPostingDetailsResponse,
    CreatePostingResponse,
    UpdatePostingStatusResponse,
    DeletePostingResponse,
} from "../Components/Postings/Types";
import type { PaginationParams } from "./types";

export async function getPostings(
    params?: PaginationParams
): Promise<GetPostingDetailsResponse> {
    return axiosClient.get("/api/posting/", { params });
}

export async function getPostingById(
    postingId: string
): Promise<GetPostingDetailsResponse> {
    return axiosClient.get(`/api/posting/${postingId}`);
}

export async function createPosting(
    posting: CreatePosting
): Promise<CreatePostingResponse> {
    return axiosClient.post("/api/posting/", posting);
}

export async function updatePosting(
    postingId: string,
    posting: UpdatePosting
): Promise<UpdatePostingStatusResponse> {
    return axiosClient.patch(`/api/posting/${postingId}`, posting);
}

export async function deletePosting(
    postingId: string
): Promise<DeletePostingResponse> {
    return axiosClient.delete(`/api/posting/${postingId}`);
}
