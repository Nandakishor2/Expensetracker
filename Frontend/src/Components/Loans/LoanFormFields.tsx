import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateLoan } from "./Types";
import { useLedgerAccountOptions } from "../../Utils/useLedgerAccountOptions";

type LoanFormFieldsProps = {
    loanDetails: CreateLoan;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

function LoanFormFields({ loanDetails, onChange }: LoanFormFieldsProps) {
    const { ledgerAccountOptions } = useLedgerAccountOptions();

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
                    id="drpLoanLedgerId"
                    name="ledger_account_id"
                    labelName="LEDGER ACCOUNT"
                    value={loanDetails.ledger_account_id}
                    dropdownItems={ledgerAccountOptions}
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
