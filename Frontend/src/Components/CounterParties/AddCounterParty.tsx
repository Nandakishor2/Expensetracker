import { useState } from "react";
import Button from "../UI/Button";
import type { CreateCounterParty } from "./Types";
import CounterPartyFormFields from "./CounterPartyFormFields";
import { createCounterParty } from "../../API/counterPartyAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddCounterPartyProps = {
    refreshTableFunction: () => Promise<void>;
};

const DEFAULT_DETAILS: CreateCounterParty = {
    name: "",
    normalized_name: "",
    contact_type: null,
    contact_description: "",
};

function AddCounterParty({ refreshTableFunction }: AddCounterPartyProps) {
    const [details, setDetails] = useState<CreateCounterParty>(DEFAULT_DETAILS);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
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
            const res = await createCounterParty(payload);
            showSuccess(res.message || "Counter party created successfully.", 3000);
            setDetails(DEFAULT_DETAILS);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create counter party"));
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
                    onClick={() => setDetails(DEFAULT_DETAILS)}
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

export default AddCounterParty;
