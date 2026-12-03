import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateLoan } from "./Types";
import { useFinancialSourceOptions } from "../../Utils/useFinancialSourceOptions";

type LoanFormFieldsProps = {
    loanDetails: CreateLoan;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

function LoanFormFields({ loanDetails, onChange }: LoanFormFieldsProps) {
    const { financialSourceOptions } = useFinancialSourceOptions();

    return (
        <>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtLoanNumber"
                    name="loan_number"
                    labelName="LOAN NUMBER"
                    value={loanDetails.loan_number}
                    placeholder="Please provide loan number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtLenderName"
                    name="lender_name"
                    labelName="LENDER NAME"
                    value={loanDetails.lender_name}
                    placeholder="Please provide lender name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id="drpLoanFinancialSource"
                    name="financial_source_id"
                    labelName="FINANCIAL SOURCE"
                    value={loanDetails.financial_source_id}
                    dropdownItems={financialSourceOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtLoanAmount"
                    name="loan_amount"
                    labelName="LOAN AMOUNT"
                    value={String(loanDetails.loan_amount || "")}
                    placeholder="Please provide loan amount"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtEmiAmount"
                    name="emi_amount"
                    labelName="EMI AMOUNT"
                    value={String(loanDetails.emi_amount || "")}
                    placeholder="Please provide EMI amount"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4"></div>
        </>
    );
}

export default LoanFormFields;
