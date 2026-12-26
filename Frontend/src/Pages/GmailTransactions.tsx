import { useCallback, useEffect, useState } from "react";
import AddGmailTransaction from "../Components/GmailTransactions/AddGmailTransaction";
import UpdateGmailTransaction from "../Components/GmailTransactions/UpdateGmailTransaction";
import ListGmailTransactions from "../Components/GmailTransactions/ListGmailTransactions";
import type { GmailTransactionDetails } from "../Components/GmailTransactions/Types";
import {
    deleteGmailTransaction,
    getGmailTransactions,
} from "../API/gmailTransactionAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function GmailTransactions() {
    const [gmailTransactions, setGmailTransactions] = useState<GmailTransactionDetails[]>([]);
    const [selectedGmailTransaction, setSelectedGmailTransaction] =
        useState<GmailTransactionDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();

    const refreshGmailTransactionsTable = useCallback(async () => {
        try {
            const responseData = await getGmailTransactions({ page: 1, limit: 100 });
            setGmailTransactions(responseData.gmail_transactions || []);
            setSelectedGmailTransaction(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Gmail transaction details could not be fetched")
                );
            }
            setGmailTransactions([]);
            setSelectedGmailTransaction(null);
        }
    }, [showFailure]);

    const handleDeleteGmailTransaction = useCallback(
        async (gmailTransactionId: string) => {
            try {
                const responseData = await deleteGmailTransaction(gmailTransactionId);
                showSuccess(responseData.message || "Gmail transaction is deleted", 3000);
                await refreshGmailTransactionsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Gmail transaction could not be deleted"));
            }
        },
        [refreshGmailTransactionsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getGmailTransactions({ page: 1, limit: 100 });
                if (active) {
                    setGmailTransactions(responseData.gmail_transactions || []);
                    setSelectedGmailTransaction(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Gmail transaction details could not be fetched")
                        );
                    }
                    setGmailTransactions([]);
                    setSelectedGmailTransaction(null);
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
                <h2 className="text-base/7 font-semibold text-white">Gmail Transactions</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your gmail transactions from here.
                </p>
            </div>
            {selectedGmailTransaction != null ? (
                <UpdateGmailTransaction
                    key={selectedGmailTransaction.id}
                    existingDetails={selectedGmailTransaction}
                    refreshTableFunction={refreshGmailTransactionsTable}
                />
            ) : (
                <AddGmailTransaction refreshTableFunction={refreshGmailTransactionsTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListGmailTransactions
                gmailTransactions={gmailTransactions}
                onEditGmailTransaction={(selected) => setSelectedGmailTransaction(selected)}
                onDeleteGmailTransaction={handleDeleteGmailTransaction}
            />
        </>
    );
}

export default GmailTransactions;
