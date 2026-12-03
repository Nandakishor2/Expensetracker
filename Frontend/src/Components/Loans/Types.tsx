export type LoanDetails = {
    id: string;
    loan_number: string;
    lender_name: string;
    loan_amount: number;
    emi_amount: number;
    financial_source_id: string;
    created_at: string;
    updated_at: string;
};

export type CreateLoan = {
    loan_number: string;
    lender_name: string;
    loan_amount: number;
    emi_amount: number;
    financial_source_id: string;
};

export type UpdateLoan = Partial<CreateLoan>;

export type GetLoanDetailsResponse = {
    message: string;
    status_code: number;
    loans?: LoanDetails[];
    loan?: LoanDetails;
};

export type CreateLoanResponse = {
    message: string;
    status_code: number;
    loan: LoanDetails;
};

export type UpdateLoanStatusResponse = CreateLoanResponse;

export type DeleteLoanResponse = {
    message: string;
    status_code: number;
};
