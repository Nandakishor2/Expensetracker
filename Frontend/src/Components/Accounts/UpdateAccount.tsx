import { useState } from "react";
import Button from "../UI/Button";
import type { AccountDetails, CreateAccount } from "./Types";
import AccountFormFields from "./AccountFormFields";
import { updateAccountDetails } from "../../API/accountAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AccountUpdateProps = {
    existingAccountDetails: AccountDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableAccount(existing: AccountDetails): CreateAccount {
    return {
        account_number: existing.account_number,
        ifscCode: existing.ifscCode,
        bankName: existing.bankName,
        closingBalance: Number(existing.closingBalance),
        financial_source_id: existing.financial_source_id,
    };
}

function UpdateAccount({ existingAccountDetails, refreshTableFunction }: AccountUpdateProps) {
    const [accountDetails, setAccountDetails] = useState<CreateAccount>(() =>
        toEditableAccount(existingAccountDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    async function funcUpdateAccountDetails() {
        setIsSubmitting(true);
        try {
            const payload: CreateAccount = {
                ...accountDetails,
                closingBalance: Number(accountDetails.closingBalance),
            };
            const res = await updateAccountDetails(existingAccountDetails.id, payload);
            showSuccess(res.message || "Account is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update account"));
        } finally {
            setIsSubmitting(false);
        }
    }

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <AccountFormFields
                accountDetails={accountDetails}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setAccountDetails((prev) => ({ ...prev, [name]: value }));
                }}
            />

            <div className="sm:col-span-9"></div>
            <div className="sm:col-span-3 flex gap-2 justify-end-safe">
                <Button
                    type="button"
                    variant="ghost"
                    onClick={() => setAccountDetails(toEditableAccount(existingAccountDetails))}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Reset
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={funcUpdateAccountDetails}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Updating..." : "Update"}
                </Button>
            </div>
        </div>
    );
}

export default UpdateAccount;
