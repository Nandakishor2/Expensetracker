import { useState } from "react";
import Button from "../UI/Button";
import type { CreateLedgerAccount, LedgerAccountDetails } from "./Types";
import LedgerAccountFormFields from "./LedgerAccountFormFields";
import { updateLedgerAccount } from "../../API/ledgerAccountAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type UpdateLedgerAccountProps = {
    existingDetails: LedgerAccountDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableDetails(existing: LedgerAccountDetails): CreateLedgerAccount {
    return {
        ledger_classification: existing.ledger_classification,
        name: existing.name,
        currency_code: existing.currency_code,
        is_active: existing.is_active,
    };
}

function UpdateLedgerAccount({
    existingDetails,
    refreshTableFunction,
}: UpdateLedgerAccountProps) {
    const [details, setDetails] = useState<CreateLedgerAccount>(() =>
        toEditableDetails(existingDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleUpdate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateLedgerAccount = {
                ...details,
                currency_code: details.currency_code.trim().toUpperCase(),
            };
            const res = await updateLedgerAccount(existingDetails.id, payload);
            showSuccess(res.message || "Ledger account is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update ledger account"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <LedgerAccountFormFields
                ledgerAccountDetails={details}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setDetails((prev) => ({
                        ...prev,
                        [name]: name === "is_active" ? value === "true" : value,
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

export default UpdateLedgerAccount;
