export type InvestmentDetails = {
    id: string;
    investment_number: string;
    investment_name: string;
    investment_amount: number;
    financial_source_id: string;
    created_at: string;
    updated_at: string;
};

export type CreateInvestment = {
    investment_number: string;
    investment_name: string;
    investment_amount: number;
    financial_source_id: string;
};

export type UpdateInvestment = Partial<CreateInvestment>;

export type GetInvestmentDetailsResponse = {
    message: string;
    status_code: number;
    investments?: InvestmentDetails[];
    investment?: InvestmentDetails;
};

export type CreateInvestmentResponse = {
    message: string;
    status_code: number;
    investment: InvestmentDetails;
};

export type UpdateInvestmentStatusResponse = CreateInvestmentResponse;

export type DeleteInvestmentResponse = {
    message: string;
    status_code: number;
};
