export type ReceivableStatus =
    | "OPEN"
    | "PARTIALLY_SETTLED"
    | "SETTLED"
    | "WRITTEN_OFF";

export type ReceivableDetails = {
    id: string;
    person_name: string;
    principle_amount: number;
    remaining_amount: number;
    due_date?: string | null;
    recievable_status: ReceivableStatus;
    expenditure_id: string;
    created_at: string;
    updated_at: string;
};

export type CreateReceivable = {
    person_name: string;
    principle_amount: number;
    due_date?: string | null;
    recievable_status: ReceivableStatus;
    expenditure_id: string;
};

export type UpdateReceivable = Partial<CreateReceivable>;

export type GetReceivableDetailsResponse = {
    message: string;
    status_code: number;
    receivables?: ReceivableDetails[];
    receivable?: ReceivableDetails;
};

export type CreateReceivableResponse = {
    message: string;
    status_code: number;
    receivable: ReceivableDetails;
};

export type UpdateReceivableStatusResponse = CreateReceivableResponse;

export type DeleteReceivableResponse = {
    message: string;
    status_code: number;
};
