import { useState } from "react";
import Button from "../UI/Button";
import type {
    JournalEntryDetails,
    UpdateJournalEntry as UpdateJournalEntryPayload,
} from "./Types";
import JournalEntryFormFields, { type JournalEntryFormState } from "./JournalEntryFormFields";
import { updateJournalEntry } from "../../API/journalEntryAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateJournalEntryProps = {
    existingDetails: JournalEntryDetails;
    counterPartyOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

function toEditableDetails(existing: JournalEntryDetails): JournalEntryFormState {
    return {
        effective_date: existing.effective_date,
        counter_party_id: existing.counter_party_id || "",
        payment_method: existing.payment_method,
        application: existing.application,
        description: existing.description,
        reference_id: existing.reference_id || "",
        meta_data_text: existing.meta_data ? JSON.stringify(existing.meta_data) : "",
    };
}

function UpdateJournalEntry({
    existingDetails,
    counterPartyOptions,
    refreshTableFunction,
}: UpdateJournalEntryProps) {
    const [details, setDetails] = useState<JournalEntryFormState>(() =>
        toEditableDetails(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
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

        setIsSubmitting(true);
        try {
            const payload: UpdateJournalEntryPayload = {
                effective_date: details.effective_date,
                counter_party_id: details.counter_party_id || null,
                payment_method: details.payment_method,
                application: details.application,
                description: details.description.trim(),
                reference_id: details.reference_id.trim() ? details.reference_id.trim() : null,
                meta_data: parsedMetaData,
            };
            const res = await updateJournalEntry(existingDetails.id, payload);
            showSuccess(res.message || "Journal entry is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update journal entry"));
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
                    onClick={() => setDetails(toEditableDetails(existingDetails))}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Reset
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={handleUpdate}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Updating..." : "Update"}
                </Button>
            </div>
        </div>
    );
}

export default UpdateJournalEntry;
