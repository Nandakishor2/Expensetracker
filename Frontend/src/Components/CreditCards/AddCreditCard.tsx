import { useState } from "react";
import Button from "../UI/Button";
import type { CreateCreditCard } from "./Types";
import CreditCardFormFields from "./CreditCardFormFields";
import { createCreditCard } from "../../API/creditCardAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddCreditCardProps = {
    refreshTableFunction: () => Promise<void>;
};

function AddCreditCard({ refreshTableFunction }: AddCreditCardProps) {
    const defaultDetails: CreateCreditCard = {
        card_number: "",
        bankName: "",
        credit_limit: 0,
        financial_source_id: "",
    };

    const [details, setDetails] = useState<CreateCreditCard>(defaultDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateCreditCard = {
                ...details,
                credit_limit: Number(details.credit_limit),
            };
            const res = await createCreditCard(payload);
            showSuccess(res.message || "Credit card created successfully.", 3000);
            setDetails(defaultDetails);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create credit card"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <CreditCardFormFields
                creditCardDetails={details}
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
                    onClick={() => setDetails(defaultDetails)}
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

export default AddCreditCard;
