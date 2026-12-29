import axiosClient from "./axiosClient";
import type {
    CreateCounterParty,
    UpdateCounterParty,
    GetCounterPartyDetailsResponse,
    GetCounterPartyDropdownResponse,
    CreateCounterPartyResponse,
    UpdateCounterPartyStatusResponse,
    DeleteCounterPartyResponse,
} from "../Components/CounterParties/Types";
import type { PaginationParams } from "./types";

export async function getCounterParties(
    params?: PaginationParams
): Promise<GetCounterPartyDetailsResponse> {
    return axiosClient.get("/api/counter_party/", { params });
}

export async function getCounterPartyDropdown(): Promise<GetCounterPartyDropdownResponse> {
    return axiosClient.get("/api/counter_party/dropdown");
}

export async function getCounterPartyById(
    counterPartyId: string
): Promise<GetCounterPartyDetailsResponse> {
    return axiosClient.get(`/api/counter_party/${counterPartyId}`);
}

export async function createCounterParty(
    counterParty: CreateCounterParty
): Promise<CreateCounterPartyResponse> {
    return axiosClient.post("/api/counter_party/", counterParty);
}

export async function updateCounterParty(
    counterPartyId: string,
    counterParty: UpdateCounterParty
): Promise<UpdateCounterPartyStatusResponse> {
    return axiosClient.patch(`/api/counter_party/${counterPartyId}`, counterParty);
}

export async function deleteCounterParty(
    counterPartyId: string
): Promise<DeleteCounterPartyResponse> {
    return axiosClient.delete(`/api/counter_party/${counterPartyId}`);
}
