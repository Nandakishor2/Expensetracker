export type CounterPartyType = "MERCHANT" | "PERSON";

export type CounterPartyDetails = {
    id: string;
    name: string;
    normalized_name: string;
    contact_type?: CounterPartyType | null;
    contact_description?: string | null;
    created_at: string;
    updated_at: string;
};

export type CreateCounterParty = {
    name: string;
    normalized_name: string;
    contact_type?: CounterPartyType | null;
    contact_description?: string | null;
};

export type UpdateCounterParty = Partial<CreateCounterParty>;

export type CounterPartyDropdownItem = {
    id: string;
    name: string;
};

export type GetCounterPartyDetailsResponse = {
    message: string;
    status_code: number;
    counter_parties?: CounterPartyDetails[];
    counter_party?: CounterPartyDetails;
};

export type GetCounterPartyDropdownResponse = {
    message: string;
    status_code: number;
    counter_parties: CounterPartyDropdownItem[];
};

export type CreateCounterPartyResponse = {
    message: string;
    status_code: number;
    counter_party: CounterPartyDetails;
};

export type UpdateCounterPartyStatusResponse = CreateCounterPartyResponse;

export type DeleteCounterPartyResponse = {
    message: string;
    status_code: number;
};
