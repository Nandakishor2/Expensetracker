import { useState } from "react";
import Button from "../UI/Button";
import type { CreateInvestment } from "./Types";
import InvestmentFormFields from "./InvestmentFormFields";
import { createInvestment } from "../../API/investmentAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddInvestmentProps = {
    refreshTableFunction: () => Promise<void>;
};

function AddInvestment({ refreshTableFunction }: AddInvestmentProps) {
    const defaultDetails: CreateInvestment = {
        investment_number: "",
        investment_name: "",
        investment_amount: 0,
        financial_source_id: "",
    };

    const [details, setDetails] = useState<CreateInvestment>(defaultDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreate = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateInvestment = {
                ...details,
                investment_amount: Number(details.investment_amount),
            };
            const res = await createInvestment(payload);
            showSuccess(res.message || "Investment created successfully.", 3000);
            setDetails(defaultDetails);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create investment"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <InvestmentFormFields
                investmentDetails={details}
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

export default AddInvestment;
