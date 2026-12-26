import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateInvestment } from "./Types";
import { useLedgerAccountOptions } from "../../Utils/useLedgerAccountOptions";

type InvestmentFormFieldsProps = {
    investmentDetails: CreateInvestment;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

function InvestmentFormFields({
    investmentDetails,
    onChange,
}: InvestmentFormFieldsProps) {
    const { ledgerAccountOptions } = useLedgerAccountOptions();

    return (
        <>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtInvestmentNumber"
                    name="investment_number"
                    labelName="INVESTMENT NUMBER"
                    value={investmentDetails.investment_number}
                    placeholder="Please provide investment number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtInvestmentName"
                    name="investment_name"
                    labelName="INVESTMENT NAME"
                    value={investmentDetails.investment_name}
                    placeholder="Please provide investment name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtInvestmentAmount"
                    name="investment_amount"
                    labelName="INVESTMENT AMOUNT"
                    value={String(investmentDetails.investment_amount)}
                    placeholder="Please provide investment amount"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpInvestmentLedgerId"
                    name="ledger_account_id"
                    labelName="LEDGER ACCOUNT"
                    value={investmentDetails.ledger_account_id}
                    dropdownItems={ledgerAccountOptions}
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default InvestmentFormFields;
