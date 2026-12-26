import { useState } from "react";
import Button from "../UI/Button";
import type { CreateLedgerAccount } from "./Types";
import LedgerAccountFormFields from "./LedgerAccountFormFields";
import { createLedgerAccount } from "../../API/ledgerAccountAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddLedgerAccountProps = {
    refreshTableFunction: () => Promise<void>;
};

const DEFAULT_DETAILS: CreateLedgerAccount = {
    ledger_classification: "ASSET",
    name: "",
    currency_code: "INR",
    is_active: true,
};

function AddLedgerAccount({ refreshTableFunction }: AddLedgerAccountProps) {
    const [details, setDetails] = useState<CreateLedgerAccount>(DEFAULT_DETAILS);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateLedgerAccount = {
                ...details,
                currency_code: details.currency_code.trim().toUpperCase(),
            };
            const res = await createLedgerAccount(payload);
            showSuccess(res.message || "Ledger account created successfully.", 3000);
            setDetails(DEFAULT_DETAILS);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create ledger account"));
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

export default AddLedgerAccount;
