import { useState } from "react";
import Button from "../UI/Button";
import type { CreateLoan, LoanDetails } from "./Types";
import LoanFormFields from "./LoanFormFields";
import { updateLoanDetails } from "../../API/LoansAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type LoanUpdateProps = {
    existingLoanDetails: LoanDetails;
    refreshTableFunction: () => Promise<void>;
};

function toEditableLoan(existing: LoanDetails): CreateLoan {
    return {
        loan_number: existing.loan_number,
        lender_name: existing.lender_name,
        loan_amount: Number(existing.loan_amount),
        emi_amount: Number(existing.emi_amount),
        financial_source_id: existing.financial_source_id,
    };
}

function UpdateLoan({ existingLoanDetails, refreshTableFunction }: LoanUpdateProps) {
    const [loanDetails, setLoanDetails] = useState<CreateLoan>(() =>
        toEditableLoan(existingLoanDetails)
    );
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    async function funcUpdateLoanDetails() {
        setIsSubmitting(true);
        try {
            const payload: CreateLoan = {
                ...loanDetails,
                loan_amount: Number(loanDetails.loan_amount),
                emi_amount: Number(loanDetails.emi_amount),
            };
            const res = await updateLoanDetails(existingLoanDetails.id, payload);
            showSuccess(res.message || "Loan is updated", 3000);
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to update loan details"));
        } finally {
            setIsSubmitting(false);
        }
    }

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
                    onClick={() => setLoanDetails(toEditableLoan(existingLoanDetails))}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    Reset
                </Button>
                <Button
                    type="button"
                    variant="primary"
                    onClick={funcUpdateLoanDetails}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    {isSubmitting ? "Updating..." : "Update"}
                </Button>
            </div>
        </div>
    );
}

export default UpdateLoan;
