import { useCallback, useEffect, useState } from "react";
import AddLoan from "../Components/Loans/AddLoan";
import UpdateLoan from "../Components/Loans/UpdateLoan";
import ListLoans from "../Components/Loans/ListLoans";
import type { LoanDetails } from "../Components/Loans/Types";
import { deleteLoanDetails, getLoanDetails } from "../API/LoansAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useFinancialSourceOptions } from "../Utils/useFinancialSourceOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function Loans() {
    const [loanList, setLoanList] = useState<LoanDetails[]>([]);
    const [selectedLoan, setSelectedLoan] = useState<LoanDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();
    const { financialSourcesMap, refreshFinancialSources } = useFinancialSourceOptions();

    const refreshLoansTable = useCallback(async () => {
        try {
            await refreshFinancialSources();
            const responseData = await getLoanDetails({ page: 1, limit: 100 });
            setLoanList(responseData.loans || []);
            setSelectedLoan(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(getErrorMessage(error, "Loan Details could not be fetched"));
            }
            setLoanList([]);
            setSelectedLoan(null);
        }
    }, [refreshFinancialSources, showFailure]);

    const deleteLoan = useCallback(
        async (loanId: string) => {
            try {
                const responseData = await deleteLoanDetails(loanId);
                showSuccess(responseData.message || "Loan is deleted", 3000);
                await refreshLoansTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Loan could not be deleted"));
            }
        },
        [refreshLoansTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getLoanDetails({ page: 1, limit: 100 });
                if (active) {
                    setLoanList(responseData.loans || []);
                    setSelectedLoan(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(getErrorMessage(error, "Loan Details could not be fetched"));
                    }
                    setLoanList([]);
                    setSelectedLoan(null);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, [showFailure]);

    return (
        <>
            <div className="border-b border-white/10 pb-3 ">
                <h2 className="text-base/7 font-semibold text-white">Loans</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your loans from here.
                </p>
            </div>
            {selectedLoan != null ? (
                <UpdateLoan
                    key={selectedLoan.id}
                    existingLoanDetails={selectedLoan}
                    refreshTableFunction={refreshLoansTable}
                />
            ) : (
                <AddLoan refreshTableFunction={refreshLoansTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListLoans
                loanDetailsList={loanList}
                financialSourcesMap={financialSourcesMap}
                onEditLoan={(loan) => setSelectedLoan(loan)}
                onDeleteLoan={deleteLoan}
            />
        </>
    );
}

export default Loans;
