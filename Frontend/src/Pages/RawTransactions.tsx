import { useCallback, useEffect, useState } from "react";
import AddRawTransaction from "../Components/RawTransactions/AddRawTransaction";
import UpdateRawTransaction from "../Components/RawTransactions/UpdateRawTransaction";
import ListRawTransactions from "../Components/RawTransactions/ListRawTransactions";
import type { RawTransactionDetails } from "../Components/RawTransactions/Types";
import { deleteRawTransaction, getRawTransactions } from "../API/rawTransactionAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function RawTransactions() {
    const [rawTransactions, setRawTransactions] = useState<RawTransactionDetails[]>([]);
    const [selectedRawTransaction, setSelectedRawTransaction] =
        useState<RawTransactionDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();

    const refreshRawTransactionsTable = useCallback(async () => {
        try {
            const responseData = await getRawTransactions({ page: 1, limit: 100 });
            setRawTransactions(responseData.raw_transactions || []);
            setSelectedRawTransaction(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Raw transaction details could not be fetched")
                );
            }
            setRawTransactions([]);
            setSelectedRawTransaction(null);
        }
    }, [showFailure]);

    const handleDeleteRawTransaction = useCallback(
        async (rawTransactionId: string) => {
            try {
                const responseData = await deleteRawTransaction(rawTransactionId);
                showSuccess(responseData.message || "Raw transaction is deleted", 3000);
                await refreshRawTransactionsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Raw transaction could not be deleted"));
            }
        },
        [refreshRawTransactionsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getRawTransactions({ page: 1, limit: 100 });
                if (active) {
                    setRawTransactions(responseData.raw_transactions || []);
                    setSelectedRawTransaction(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Raw transaction details could not be fetched")
                        );
                    }
                    setRawTransactions([]);
                    setSelectedRawTransaction(null);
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
                <h2 className="text-base/7 font-semibold text-white">Raw Transactions</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your raw transactions from here.
                </p>
            </div>
            {selectedRawTransaction != null ? (
                <UpdateRawTransaction
                    key={selectedRawTransaction.id}
                    existingDetails={selectedRawTransaction}
                    refreshTableFunction={refreshRawTransactionsTable}
                />
            ) : (
                <AddRawTransaction refreshTableFunction={refreshRawTransactionsTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListRawTransactions
                rawTransactions={rawTransactions}
                onEditRawTransaction={(selected) => setSelectedRawTransaction(selected)}
                onDeleteRawTransaction={handleDeleteRawTransaction}
            />
        </>
    );
}

export default RawTransactions;
