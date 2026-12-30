import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateRawTransaction } from "./Types";
import { APPLICATION_OPTIONS, PAYMENT_METHOD_OPTIONS } from "../../Utils/transactionEnums";

type RawTransactionFormFieldsProps = {
    rawTransactionDetails: CreateRawTransaction;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

const DIRECTION_OPTIONS: Record<string, string> = {
    DEBIT: "Debit",
    CREDIT: "Credit",
};

function RawTransactionFormFields({
    rawTransactionDetails,
    onChange,
}: RawTransactionFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtLastFour"
                    name="last_four"
                    labelName="LAST FOUR"
                    value={rawTransactionDetails.last_four}
                    placeholder="E.g. 1234"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtInstitution"
                    name="institution"
                    labelName="INSTITUTION"
                    value={rawTransactionDetails.institution}
                    placeholder="E.g. HDFC, SBI"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtToRaw"
                    name="to_raw"
                    labelName="TO RAW"
                    value={rawTransactionDetails.to_raw}
                    placeholder="Raw receiver"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtNormalizedReceiver"
                    name="normalized_receiver"
                    labelName="NORMALIZED RECEIVER"
                    value={rawTransactionDetails.normalized_receiver}
                    placeholder="Normalized receiver"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtRawAmount"
                    name="amount"
                    labelName="AMOUNT (₹)"
                    value={String(rawTransactionDetails.amount)}
                    placeholder="Amount in rupees (e.g. 500.50)"
                    type="number"
                    step="0.01"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtRawCurrencyCode"
                    name="currency_code"
                    labelName="CURRENCY CODE"
                    value={rawTransactionDetails.currency_code}
                    placeholder="INR"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpDirection"
                    name="direction"
                    labelName="DIRECTION"
                    value={rawTransactionDetails.direction}
                    dropdownItems={DIRECTION_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpRawPaymentMethod"
                    name="payment_method"
                    labelName="PAYMENT METHOD"
                    value={rawTransactionDetails.payment_method}
                    dropdownItems={PAYMENT_METHOD_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpRawApplication"
                    name="application"
                    labelName="APPLICATION"
                    value={rawTransactionDetails.application}
                    dropdownItems={APPLICATION_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtExternalRef"
                    name="external_ref"
                    labelName="EXTERNAL REF"
                    value={rawTransactionDetails.external_ref || ""}
                    placeholder="Optional external reference"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtTransactionDate"
                    name="transaction_date"
                    labelName="TRANSACTION DATE"
                    value={rawTransactionDetails.transaction_date}
                    type="date"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtConfidence"
                    name="confidence"
                    labelName="CONFIDENCE"
                    value={String(rawTransactionDetails.confidence)}
                    placeholder="Confidence score"
                    type="number"
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default RawTransactionFormFields;
