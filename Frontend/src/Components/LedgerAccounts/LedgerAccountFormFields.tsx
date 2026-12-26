import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateLedgerAccount } from "./Types";

type LedgerAccountFormFieldsProps = {
    ledgerAccountDetails: CreateLedgerAccount;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

const LEDGER_CLASSIFICATION_OPTIONS: Record<string, string> = {
    ASSET: "Asset",
    LIABILITY: "Liability",
    EXPENSE: "Expense",
    INCOME: "Income",
    EQUITY: "Equity",
};

function LedgerAccountFormFields({
    ledgerAccountDetails,
    onChange,
}: LedgerAccountFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpLedgerClassification"
                    name="ledger_classification"
                    labelName="CLASSIFICATION"
                    value={ledgerAccountDetails.ledger_classification}
                    dropdownItems={LEDGER_CLASSIFICATION_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtLedgerName"
                    name="name"
                    labelName="NAME"
                    value={ledgerAccountDetails.name}
                    placeholder="Please provide ledger account name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtCurrencyCode"
                    name="currency_code"
                    labelName="CURRENCY CODE"
                    value={ledgerAccountDetails.currency_code}
                    placeholder="INR"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpLedgerIsActive"
                    name="is_active"
                    labelName="STATUS"
                    value={String(ledgerAccountDetails.is_active)}
                    dropdownItems={{ true: "Active", false: "Inactive" }}
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default LedgerAccountFormFields;
