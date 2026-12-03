import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateCreditCard } from "./Types";
import { useFinancialSourceOptions } from "../../Utils/useFinancialSourceOptions";

type CreditCardFormFieldsProps = {
    creditCardDetails: CreateCreditCard;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

function CreditCardFormFields({ creditCardDetails, onChange }: CreditCardFormFieldsProps) {
    const { financialSourceOptions } = useFinancialSourceOptions();

    return (
        <>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtCardNumber"
                    name="card_number"
                    labelName="CARD NUMBER"
                    value={creditCardDetails.card_number}
                    placeholder="Please provide card number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtCreditCardBankName"
                    name="bankName"
                    labelName="BANK NAME"
                    value={creditCardDetails.bankName}
                    placeholder="Please provide issuing bank name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtCreditLimit"
                    name="credit_limit"
                    labelName="CREDIT LIMIT"
                    value={String(creditCardDetails.credit_limit || "")}
                    placeholder="Please provide credit limit"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpCreditCardFinancialSource"
                    name="financial_source_id"
                    labelName="FINANCIAL SOURCE"
                    value={creditCardDetails.financial_source_id}
                    dropdownItems={financialSourceOptions}
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default CreditCardFormFields;
