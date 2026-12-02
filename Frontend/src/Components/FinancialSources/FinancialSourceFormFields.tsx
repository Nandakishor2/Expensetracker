import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateFinancialSource } from "./Types";

type FinancialSourceFormFieldsProps = {
    financialSourceDetails: CreateFinancialSource;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

const SOURCE_TYPE_OPTIONS: Record<string, string> = {
    Savings: "Savings",
    Current: "Current",
    Salary: "Salary",
    FixedDeposit: "Fixed Deposit",
    RecurringDeposit: "Recurring Deposit",
    Loan: "Loan",
    CreditCard: "Credit Card",
};

function FinancialSourceFormFields({
    financialSourceDetails,
    onChange,
}: FinancialSourceFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-4">
                <SelectGroup
                    id="drpSourceType"
                    name="source_type"
                    labelName="SOURCE TYPE"
                    value={financialSourceDetails.source_type}
                    dropdownItems={SOURCE_TYPE_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id="drpIsActive"
                    name="is_active"
                    labelName="STATUS"
                    value={String(financialSourceDetails.is_active)}
                    dropdownItems={{ true: "Active", false: "Inactive" }}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtSourceDescription"
                    name="source_description"
                    labelName="SOURCE DESCRIPTION"
                    value={financialSourceDetails.source_description}
                    placeholder="Please provide source description"
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default FinancialSourceFormFields;
