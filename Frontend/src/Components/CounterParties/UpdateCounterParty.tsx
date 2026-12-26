import { useState } from "react";
import Button from "../UI/Button";
import type { CounterPartyDetails, CreateCounterParty } from "./Types";
import CounterPartyFormFields from "./CounterPartyFormFields";
import { updateCounterParty } from "../../API/counterPartyAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateCounterPartyProps = {
    existingDetails: CounterPartyDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableDetails(existing: CounterPartyDetails): CreateCounterParty {
    return {
        name: existing.name,
        normalized_name: existing.normalized_name,
        contact_type: existing.contact_type ?? null,
        contact_description: existing.contact_description ?? "",
    };
}

function UpdateCounterParty({
    existingDetails,
    refreshTableFunction,
}: UpdateCounterPartyProps) {
    const [details, setDetails] = useState<CreateCounterParty>(() =>
        toEditableDetails(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateCounterParty = {
                name: details.name,
                normalized_name: details.normalized_name,
                contact_type: details.contact_type || null,
                contact_description: details.contact_description?.trim()
                    ? details.contact_description.trim()
                    : null,
            };
            const res = await updateCounterParty(existingDetails.id, payload);
            showSuccess(res.message || "Counter party is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update counter party"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <CounterPartyFormFields
                counterPartyDetails={details}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setDetails((prev) => ({
                        ...prev,
                        [name]: name === "contact_type" ? (value || null) : value,
                    }));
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

export default UpdateCounterParty;
