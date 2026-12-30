import { useState } from "react";
import Button from "../UI/Button";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateJournalEntry } from "./Types";
import type { CreatePostingBase } from "../Postings/Types";
import JournalEntryFormFields, { type JournalEntryFormState } from "./JournalEntryFormFields";
import { createJournalEntry } from "../../API/journalEntryAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";
import { formatToISTDateInput } from "../../Utils/dateUtils";

type AddJournalEntryProps = {
    counterPartyOptions: Record<string, string>;
    ledgerAccountOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

type PostingDraftRow = {
    ledger_account_id: string;
    amount_minor: string;
};

function getDefaultDetails(): JournalEntryFormState {
    return {
        effective_date: formatToISTDateInput(new Date()),
        counter_party_id: "",
        payment_method: "UPI",
        application: "OTHER",
        description: "",
        reference_id: "",
        meta_data_text: "",
    };
}

function getDefaultPostingRows(): PostingDraftRow[] {
    return [
        { ledger_account_id: "", amount_minor: "" },
        { ledger_account_id: "", amount_minor: "" },
    ];
}

function AddJournalEntry({
    counterPartyOptions,
    ledgerAccountOptions,
    refreshTableFunction,
}: AddJournalEntryProps) {
    const [details, setDetails] = useState<JournalEntryFormState>(getDefaultDetails);
    const [postingRows, setPostingRows] = useState<PostingDraftRow[]>(getDefaultPostingRows);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handlePostingChange = (
        index: number,
        field: keyof PostingDraftRow,
        value: string
    ) => {
        setPostingRows((prev) =>
            prev.map((row, i) => (i === index ? { ...row, [field]: value } : row))
        );
    };

    const handleCreate = async () => {
        if (!details.description.trim()) {
            showFailure("Description is required");
            return;
        }

        let parsedMetaData: Record<string, unknown> | null = null;
        if (details.meta_data_text.trim()) {
            try {
                const parsed: unknown = JSON.parse(details.meta_data_text);
                if (typeof parsed !== "object" || parsed === null || Array.isArray(parsed)) {
                    showFailure("Meta Data must be a valid JSON object");
                    return;
                }
                parsedMetaData = parsed as Record<string, unknown>;
            } catch {
                showFailure("Meta Data must be valid JSON");
                return;
            }
        }

        const postings: CreatePostingBase[] = [];
        let netSumPaise = 0;
        for (let i = 0; i < postingRows.length; i += 1) {
            const row = postingRows[i];
            if (!row.ledger_account_id) {
                showFailure(`Please select a Ledger Account for posting ${i + 1}`);
                return;
            }
            const amount = Number.parseFloat(row.amount_minor);
            if (!Number.isFinite(amount) || Math.round(amount * 100) === 0) {
                showFailure(`Please enter a non-zero amount for posting ${i + 1}`);
                return;
            }
            netSumPaise += Math.round(amount * 100);
            postings.push({
                ledger_account_id: row.ledger_account_id,
                amount_minor: Number(amount.toFixed(2)),
            });
        }

        if (postings.length < 2 || netSumPaise !== 0) {
            showFailure("At least 2 postings are required and their signed amounts must sum to 0");
            return;
        }

        setIsSubmitting(true);
        try {
            const payload: CreateJournalEntry = {
                effective_date: details.effective_date,
                counter_party_id: details.counter_party_id || null,
                payment_method: details.payment_method,
                application: details.application,
                description: details.description.trim(),
                reference_id: details.reference_id.trim() ? details.reference_id.trim() : null,
                meta_data: parsedMetaData,
                postings,
            };
            const res = await createJournalEntry(payload);
            showSuccess(res.message || "Journal entry created successfully.", 3000);
            setDetails(getDefaultDetails());
            setPostingRows(getDefaultPostingRows());
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create journal entry"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <JournalEntryFormFields
                journalEntryDetails={details}
                counterPartyOptions={counterPartyOptions}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setDetails((prev) => ({ ...prev, [name]: value }));
                }}
            />

            <div className="sm:col-span-12 mt-2 border-t border-white/10 pt-3">
                <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-semibold tracking-wide text-gray-300 uppercase">
                        Balanced Postings (min 2, signed sum = 0)
                    </span>
                    <Button
                        type="button"
                        variant="ghost"
                        onClick={() =>
                            setPostingRows((prev) => [
                                ...prev,
                                { ledger_account_id: "", amount_minor: "" },
                            ])
                        }
                        className="text-xs"
                        disabled={isSubmitting}
                    >
                        + Add Posting
                    </Button>
                </div>
                <div className="grid sm:grid-cols-12 gap-2">
                    {postingRows.map((row, index) => (
                        <div key={`posting-draft-${index}`} className="sm:col-span-12 grid sm:grid-cols-12 gap-2 items-end">
                            <div className="sm:col-span-6">
                                <SelectGroup
                                    id={`drpEntryPostingAccount-${index}`}
                                    name="ledger_account_id"
                                    labelName={`POSTING ${index + 1} LEDGER ACCOUNT`}
                                    value={row.ledger_account_id}
                                    dropdownItems={ledgerAccountOptions}
                                    onChange={(e) =>
                                        handlePostingChange(index, "ledger_account_id", e.target.value)
                                    }
                                />
                            </div>
                            <div className="sm:col-span-4">
                                <TextGroup
                                    id={`txtEntryPostingAmount-${index}`}
                                    name="amount_minor"
                                    labelName="AMOUNT (₹)"
                                    value={row.amount_minor}
                                    placeholder="+Debit / -Credit (e.g. 500 or -500)"
                                    type="number"
                                    step="0.01"
                                    onChange={(e) =>
                                        handlePostingChange(index, "amount_minor", e.target.value)
                                    }
                                />
                            </div>
                            <div className="sm:col-span-2 flex justify-end">
                                {postingRows.length > 2 && (
                                    <Button
                                        type="button"
                                        variant="ghost"
                                        onClick={() =>
                                            setPostingRows((prev) =>
                                                prev.filter((_, i) => i !== index)
                                            )
                                        }
                                        className="text-xs"
                                        disabled={isSubmitting}
                                    >
                                        Remove
                                    </Button>
                                )}
                            </div>
                        </div>
                    ))}
                </div>
            </div>

            <div className="sm:col-span-9"></div>
            <div className="sm:col-span-3 flex gap-2 justify-end-safe">
                <Button
                    type="button"
                    variant="ghost"
                    onClick={() => {
                        setDetails(getDefaultDetails());
                        setPostingRows(getDefaultPostingRows());
                    }}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Clear
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={handleCreate}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Adding..." : "Add"}
                </Button>
            </div>
        </div>
    );
}

export default AddJournalEntry;
