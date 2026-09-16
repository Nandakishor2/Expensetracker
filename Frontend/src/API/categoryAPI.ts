import axiosClient from "./axiosClient";
import type { 
    CreateCategory, 
    UpdateCategory, 
    GetCategoryDetailsResponse, 
    CreateNewCategoryResponse, 
    UpdateCategoryDetailsResponse, 
    DeleteCategoryDetailsResponse 
} from "../Components/Categories/Types";

export async function getCategoryDetails(filters?: any): Promise<GetCategoryDetailsResponse> {
    return axiosClient.get("/categories/", { params: filters });
}

export async function getCategoryById(categoryID: string): Promise<GetCategoryDetailsResponse> {
    return axiosClient.get(`/categories/${categoryID}`);
}

export async function createCategoryDetails(categoryDetails: CreateCategory): Promise<CreateNewCategoryResponse> {
    return axiosClient.post("/categories/", categoryDetails);
}

export async function updateCategoryDetails(categoryID: string, categoryDetails: UpdateCategory): Promise<UpdateCategoryDetailsResponse> {
    return axiosClient.put(`/categories/${categoryID}`, categoryDetails);
}

export async function deleteCategoryDetails(categoryID: string): Promise<DeleteCategoryDetailsResponse> {
    return axiosClient.delete(`/categories/${categoryID}`);
}
