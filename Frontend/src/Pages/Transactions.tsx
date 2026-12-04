import { useCallback, useEffect, useState } from "react";
import AddTransaction from "../Components/Transactions/AddTransaction";
import AddMultipleTransactions from "../Components/Transactions/AddMultipleTransactions";
import UpdateTransaction from "../Components/Transactions/UpdateTransaction";
import ListTransactions from "../Components/Transactions/ListTransactions";
import type { TransactionDetails } from "../Components/Transactions/Types";
import { deleteTransaction, getTransactions } from "../API/transactionAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useFinancialSourceOptions } from "../Utils/useFinancialSourceOptions";
import { useApplicationOptions } from "../Utils/useApplicationOptions";
import { useExpenditureOptions } from "../Utils/useExpenditureOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";
import Button from "../Components/UI/Button";

function Transactions() {
    const [transactions, setTransactions] = useState<TransactionDetails[]>([]);
    const [selectedTransaction, setSelectedTransaction] =
        useState<TransactionDetails | null>(null);
    const [createMode, setCreateMode] = useState<"single" | "multiple">("single");
    const { showSuccess, showFailure } = useAPIResponse();
    const {
        financialSourcesMap,
        financialSourceOptions,
        refreshFinancialSources,
    } = useFinancialSourceOptions();
    const { applicationsMap, applicationOptions, refreshApplications } =
        useApplicationOptions();
    const { expendituresMap, expenditureOptions, refreshExpenditures } =
        useExpenditureOptions();

    const refreshTransactionsTable = useCallback(async () => {
        try {
            await Promise.all([
                refreshFinancialSources(),
                refreshApplications(),
                refreshExpenditures(),
            ]);
            const responseData = await getTransactions({ page: 1, limit: 100 });
            setTransactions(responseData.transactions || []);
            setSelectedTransaction(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(getErrorMessage(error, "Transactions could not be fetched"));
            }
            setTransactions([]);
            setSelectedTransaction(null);
        }
    }, [refreshFinancialSources, refreshApplications, refreshExpenditures, showFailure]);

    const handleDeleteTransaction = useCallback(
        async (transactionId: string) => {
            try {
                const responseData = await deleteTransaction(transactionId);
                showSuccess(responseData.message || "Transaction is deleted", 3000);
                await refreshTransactionsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Transaction could not be deleted"));
            }
        },
        [refreshTransactionsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getTransactions({ page: 1, limit: 100 });
                if (active) {
                    setTransactions(responseData.transactions || []);
                    setSelectedTransaction(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(getErrorMessage(error, "Transactions could not be fetched"));
                    }
                    setTransactions([]);
                    setSelectedTransaction(null);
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
                <h2 className="text-base/7 font-semibold text-white">Transactions</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your transactions from here.
                </p>
            </div>
            {selectedTransaction != null ? (
                <UpdateTransaction
                    key={selectedTransaction.id}
                    existingDetails={selectedTransaction}
                    financialSourceOptions={financialSourceOptions}
                    applicationOptions={applicationOptions}
                    expenditureOptions={expenditureOptions}
                    refreshTableFunction={refreshTransactionsTable}
                />
            ) : (
                <>
                    <div className="flex gap-2 mt-4">
                        <Button
                            type="button"
                            variant={createMode === "single" ? "primary" : "ghost"}
                            onClick={() => setCreateMode("single")}
                            className="text-sm"
                        >
                            Single Transaction
                        </Button>
                        <Button
                            type="button"
                            variant={createMode === "multiple" ? "primary" : "ghost"}
                            onClick={() => setCreateMode("multiple")}
                            className="text-sm"
                        >
                            Multiple Transactions
                        </Button>
                    </div>
                    {createMode === "single" ? (
                        <AddTransaction
                            financialSourceOptions={financialSourceOptions}
                            applicationOptions={applicationOptions}
                            expenditureOptions={expenditureOptions}
                            refreshTableFunction={refreshTransactionsTable}
                        />
                    ) : (
                        <AddMultipleTransactions
                            financialSourceOptions={financialSourceOptions}
                            applicationOptions={applicationOptions}
                            expenditureOptions={expenditureOptions}
                            refreshTableFunction={refreshTransactionsTable}
                        />
                    )}
                </>
            )}

            <hr className="mt-4 mb-2" />
            <ListTransactions
                transactions={transactions}
                financialSourcesMap={financialSourcesMap}
                applicationsMap={applicationsMap}
                expendituresMap={expendituresMap}
                onEditTransaction={(selected) => setSelectedTransaction(selected)}
                onDeleteTransaction={handleDeleteTransaction}
            />
        </>
    );
}

export default Transactions;
