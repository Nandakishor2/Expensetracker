import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { Application, PaymentMethod } from "../RawTransactions/Types";
import { APPLICATION_OPTIONS, PAYMENT_METHOD_OPTIONS } from "../../Utils/transactionEnums";

export type JournalEntryFormState = {
    effective_date: string;
    counter_party_id: string;
    payment_method: PaymentMethod;
    application: Application;
    description: string;
    reference_id: string;
    meta_data_text: string;
};

type JournalEntryFormFieldsProps = {
    journalEntryDetails: JournalEntryFormState;
    counterPartyOptions: Record<string, string>;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

function JournalEntryFormFields({
    journalEntryDetails,
    counterPartyOptions,
    onChange,
}: JournalEntryFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtEffectiveDate"
                    name="effective_date"
                    labelName="EFFECTIVE DATE"
                    value={journalEntryDetails.effective_date}
                    type="date"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpJournalCounterParty"
                    name="counter_party_id"
                    labelName="COUNTER PARTY"
                    value={journalEntryDetails.counter_party_id}
                    dropdownItems={counterPartyOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpJournalPaymentMethod"
                    name="payment_method"
                    labelName="PAYMENT METHOD"
                    value={journalEntryDetails.payment_method}
                    dropdownItems={PAYMENT_METHOD_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpJournalApplication"
                    name="application"
                    labelName="APPLICATION"
                    value={journalEntryDetails.application}
                    dropdownItems={APPLICATION_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtDescription"
                    name="description"
                    labelName="DESCRIPTION"
                    value={journalEntryDetails.description}
                    placeholder="Purpose of the transaction"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtReferenceId"
                    name="reference_id"
                    labelName="REFERENCE ID"
                    value={journalEntryDetails.reference_id}
                    placeholder="Optional UPI / transaction reference ID"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-4">
                <TextGroup
                    id="txtMetaData"
                    name="meta_data_text"
                    labelName="META DATA (JSON)"
                    value={journalEntryDetails.meta_data_text}
                    placeholder='Optional JSON, e.g. {"note": "lunch"}'
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default JournalEntryFormFields;
