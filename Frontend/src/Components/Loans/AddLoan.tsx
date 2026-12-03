import { useState } from "react";
import Button from "../UI/Button";
import type { CreateLoan } from "./Types";
import LoanFormFields from "./LoanFormFields";
import { createLoanDetails } from "../../API/LoansAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddLoanProps = {
    refreshTableFunction: () => Promise<void>;
};

function AddLoan({ refreshTableFunction }: AddLoanProps) {
    const defaultLoanDetails: CreateLoan = {
        loan_number: "",
        lender_name: "",
        loan_amount: 0,
        emi_amount: 0,
        financial_source_id: "",
    };

    const [loanDetails, setLoanDetails] = useState<CreateLoan>(defaultLoanDetails);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleCreateLoan = async () => {
        setIsSubmitting(true);
        try {
            const payload: CreateLoan = {
                ...loanDetails,
                loan_amount: Number(loanDetails.loan_amount),
                emi_amount: Number(loanDetails.emi_amount),
            };
            const res = await createLoanDetails(payload);
            showSuccess(res.message || "Loan created successfully.", 3000);
            setLoanDetails(defaultLoanDetails);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create loan"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="grid sm:grid-cols-12 mt-5 gap-2">
            <LoanFormFields
                loanDetails={loanDetails}
                onChange={(e) => {
                    const { name, value } = e.target;
                    setLoanDetails((prev) => ({ ...prev, [name]: value }));
                }}
            />

            <div className="sm:col-span-9"></div>
            <div className="sm:col-span-3 flex gap-2 justify-end-safe">
                <Button
                    type="button"
                    variant="ghost"
                    onClick={() => setLoanDetails(defaultLoanDetails)}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Clear
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={handleCreateLoan}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Adding..." : "Add"}
                </Button>
            </div>
        </div>
    );
}

export default AddLoan;
