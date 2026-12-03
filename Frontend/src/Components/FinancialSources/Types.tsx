export type FinancialSourceType =
    | "Savings"
    | "Current"
    | "Salary"
    | "FixedDeposit"
    | "RecurringDeposit"
    | "Loan"
    | "CreditCard";

export type FinancialSourceDetails = {
    id: string;
    source_type: FinancialSourceType;
    is_active: boolean;
    source_description: string;
    created_at: string;
    updated_at: string;
};

export type CreateFinancialSource = {
    source_type: FinancialSourceType;
    is_active: boolean;
    source_description: string;
};

export type UpdateFinancialSource = Partial<CreateFinancialSource>;

export type GetFinancialSourceDetailsResponse = {
    message: string;
    status_code: number;
    financial_sources?: FinancialSourceDetails[];
    financial_source?: FinancialSourceDetails;
};

export type CreateFinancialSourceResponse = {
    message: string;
    status_code: number;
    financial_source: FinancialSourceDetails;
};

export type UpdateFinancialSourceStatusResponse = CreateFinancialSourceResponse;

export type DeleteFinancialSourceResponse = {
    message: string;
    status_code: number;
};
