import axiosClient from "./axiosClient";
import type {
    CreateCreditCard,
    UpdateCreditCard,
    GetCreditCardDetailsResponse,
    CreateCreditCardResponse,
    UpdateCreditCardStatusResponse,
    DeleteCreditCardResponse,
} from "../Components/CreditCards/Types";
import type { PaginationParams } from "./financialSourceAPI";

export async function getCreditCards(params?: PaginationParams): Promise<GetCreditCardDetailsResponse> {
    return axiosClient.get("/api/credit_card/", { params });
}

export async function getCreditCardById(creditCardId: string): Promise<GetCreditCardDetailsResponse> {
    return axiosClient.get(`/api/credit_card/${creditCardId}`);
}

export async function createCreditCard(creditCard: CreateCreditCard): Promise<CreateCreditCardResponse> {
    return axiosClient.post("/api/credit_card/", creditCard);
}

export async function updateCreditCard(
    creditCardId: string,
    creditCard: UpdateCreditCard
): Promise<UpdateCreditCardStatusResponse> {
    return axiosClient.patch(`/api/credit_card/${creditCardId}`, creditCard);
}

export async function deleteCreditCard(creditCardId: string): Promise<DeleteCreditCardResponse> {
    return axiosClient.delete(`/api/credit_card/${creditCardId}`);
}
