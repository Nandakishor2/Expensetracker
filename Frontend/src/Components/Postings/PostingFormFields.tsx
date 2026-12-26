import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreatePosting } from "./Types";

type PostingFormFieldsProps = {
    postingDetails: CreatePosting;
    journalEntryOptions: Record<string, string>;
    ledgerAccountOptions: Record<string, string>;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

function PostingFormFields({
    postingDetails,
    journalEntryOptions,
    ledgerAccountOptions,
    onChange,
}: PostingFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpPostingJournalEntry"
                    name="journal_entry_id"
                    labelName="JOURNAL ENTRY"
                    value={postingDetails.journal_entry_id}
                    dropdownItems={journalEntryOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpPostingLedgerAccount"
                    name="ledger_account_id"
                    labelName="LEDGER ACCOUNT"
                    value={postingDetails.ledger_account_id}
                    dropdownItems={ledgerAccountOptions}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtAmountMinor"
                    name="amount_minor"
                    labelName="AMOUNT (PAISA)"
                    value={String(postingDetails.amount_minor || "")}
                    placeholder="Signed non-zero paisa (e.g. 50000)"
                    type="number"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtApplicationUsed"
                    name="application_used"
                    labelName="APPLICATION USED"
                    value={postingDetails.application_used}
                    placeholder="E.g. GPay, PhonePe, HDFC"
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default PostingFormFields;
