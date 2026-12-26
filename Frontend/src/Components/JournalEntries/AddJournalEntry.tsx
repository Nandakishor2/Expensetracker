import { useState } from "react";
import Button from "../UI/Button";
import type { CreateJournalEntry } from "./Types";
import JournalEntryFormFields, { type JournalEntryFormState } from "./JournalEntryFormFields";
import { createJournalEntry } from "../../API/journalEntryAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";
import { formatToISTDateInput } from "../../Utils/dateUtils";

type AddJournalEntryProps = {
    counterPartyOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

function getDefaultDetails(): JournalEntryFormState {
    return {
        effective_date: formatToISTDateInput(new Date()),
        counter_party_id: "",
        payment_method: "UPI",
        reference_id: "",
        meta_data_text: "",
    };
}

function AddJournalEntry({
    counterPartyOptions,
    refreshTableFunction,
}: AddJournalEntryProps) {
    const [details, setDetails] = useState<JournalEntryFormState>(getDefaultDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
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

        setIsSubmitting(true);
        try {
            const payload: CreateJournalEntry = {
                effective_date: details.effective_date,
                counter_party_id: details.counter_party_id || null,
                payment_method: details.payment_method,
                reference_id: details.reference_id.trim() ? details.reference_id.trim() : null,
                meta_data: parsedMetaData,
            };
            const res = await createJournalEntry(payload);
            showSuccess(res.message || "Journal entry created successfully.", 3000);
            setDetails(getDefaultDetails());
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

            <div className="sm:col-span-9"></div>
            <div className="sm:col-span-3 flex gap-2 justify-end-safe">
                <Button
                    type="button"
                    variant="ghost"
                    onClick={() => setDetails(getDefaultDetails())}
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
