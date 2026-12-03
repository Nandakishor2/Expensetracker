export type CreditCardDetails = {
    id: string;
    card_number: string;
    bankName: string;
    credit_limit: number;
    financial_source_id: string;
    created_at: string;
    updated_at: string;
};

export type CreateCreditCard = {
    card_number: string;
    bankName: string;
    credit_limit: number;
    financial_source_id: string;
};

export type UpdateCreditCard = Partial<CreateCreditCard>;

export type GetCreditCardDetailsResponse = {
    message: string;
    status_code: number;
    credit_cards?: CreditCardDetails[];
    credit_card?: CreditCardDetails;
};

export type CreateCreditCardResponse = {
    message: string;
    status_code: number;
    credit_card: CreditCardDetails;
};

export type UpdateCreditCardStatusResponse = CreateCreditCardResponse;

export type DeleteCreditCardResponse = {
    message: string;
    status_code: number;
};
