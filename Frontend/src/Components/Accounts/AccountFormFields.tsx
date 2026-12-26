import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateAccount } from "./Types";
import { useLedgerAccountOptions } from "../../Utils/useLedgerAccountOptions";

type AccountFormFieldsProps = {
    accountDetails: CreateAccount;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

function AccountFormFields({ accountDetails, onChange }: AccountFormFieldsProps) {
    const { ledgerAccountOptions } = useLedgerAccountOptions();

    return (
        <>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtBankName"
                    name="bankName"
                    labelName="BANK NAME"
                    value={accountDetails.bankName}
                    placeholder="Please provide your bank name"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtIfsc"
                    name="ifscCode"
                    labelName="IFSC CODE"
                    value={accountDetails.ifscCode}
                    placeholder="Please provide your IFSC code"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <SelectGroup
                    id="drpAccountLedgerId"
                    name="ledger_account_id"
                    labelName="LEDGER ACCOUNT"
                    value={accountDetails.ledger_account_id}
                    dropdownItems={ledgerAccountOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtAccountNumber"
                    name="account_number"
                    labelName="ACCOUNT NUMBER"
                    value={accountDetails.account_number}
                    placeholder="Please provide your account number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtClosingBalance"
                    name="closingBalance"
                    labelName="CLOSING BALANCE"
                    value={String(accountDetails.closingBalance)}
                    placeholder="Please provide your closing balance"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4"></div>
        </>
    );
}

export default AccountFormFields;
