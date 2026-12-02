import { useState } from "react";
import Button from "../UI/Button";
import type { CreateAccount } from "./Types";
import AccountFormFields from "./AccountFormFields";
import { createAccount } from "../../API/accountAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddAccountProps = {
    refreshTableFunction: () => Promise<void>;
};

function AddAccount({ refreshTableFunction }: AddAccountProps) {
    const defaultAccountDetails: CreateAccount = {
        account_number: "",
        ifscCode: "",
        bankName: "",
        closingBalance: 0,
        financial_source_id: "",
    };

    const [accountDetails, setAccountDetails] = useState<CreateAccount>(defaultAccountDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreateAccount = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateAccount = {
                ...accountDetails,
                closingBalance: Number(accountDetails.closingBalance),
            };
            const res = await createAccount(payload);
            showSuccess(res.message || "Account created successfully.", 3000);
            setAccountDetails(defaultAccountDetails);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create account"));
        } finally {
            setIsSubmitting(false);
        }
    };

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
                    onClick={() => setAccountDetails(defaultAccountDetails)}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Clear
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={handleCreateAccount}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Adding..." : "Add"}
                </Button>
            </div>
        </div>
    );
}

export default AddAccount;
