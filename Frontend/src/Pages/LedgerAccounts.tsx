import { useCallback, useEffect, useState } from "react";
import AddLedgerAccount from "../Components/LedgerAccounts/AddLedgerAccount";
import UpdateLedgerAccount from "../Components/LedgerAccounts/UpdateLedgerAccount";
import ListLedgerAccounts from "../Components/LedgerAccounts/ListLedgerAccounts";
import type { LedgerAccountDetails } from "../Components/LedgerAccounts/Types";
import { deleteLedgerAccount, getLedgerAccounts } from "../API/ledgerAccountAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function LedgerAccounts() {
    const [ledgerAccounts, setLedgerAccounts] = useState<LedgerAccountDetails[]>([]);
    const [selectedLedgerAccount, setSelectedLedgerAccount] =
        useState<LedgerAccountDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();

    const refreshLedgerAccountsTable = useCallback(async () => {
        try {
            const responseData = await getLedgerAccounts({ page: 1, limit: 100 });
            setLedgerAccounts(responseData.ledger_accounts || []);
            setSelectedLedgerAccount(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Ledger account details could not be fetched")
                );
            }
            setLedgerAccounts([]);
            setSelectedLedgerAccount(null);
        }
    }, [showFailure]);

    const handleDeleteLedgerAccount = useCallback(
        async (ledgerAccountId: string) => {
            try {
                const responseData = await deleteLedgerAccount(ledgerAccountId);
                showSuccess(responseData.message || "Ledger account is deleted", 3000);
                await refreshLedgerAccountsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Ledger account could not be deleted"));
            }
        },
        [refreshLedgerAccountsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getLedgerAccounts({ page: 1, limit: 100 });
                if (active) {
                    setLedgerAccounts(responseData.ledger_accounts || []);
                    setSelectedLedgerAccount(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Ledger account details could not be fetched")
                        );
                    }
                    setLedgerAccounts([]);
                    setSelectedLedgerAccount(null);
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
                <h2 className="text-base/7 font-semibold text-white">Ledger Accounts</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your ledger accounts from here.
                </p>
            </div>
            {selectedLedgerAccount != null ? (
                <UpdateLedgerAccount
                    key={selectedLedgerAccount.id}
                    existingDetails={selectedLedgerAccount}
                    refreshTableFunction={refreshLedgerAccountsTable}
                />
            ) : (
                <AddLedgerAccount refreshTableFunction={refreshLedgerAccountsTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListLedgerAccounts
                ledgerAccounts={ledgerAccounts}
                onEditLedgerAccount={(selected) => setSelectedLedgerAccount(selected)}
                onDeleteLedgerAccount={handleDeleteLedgerAccount}
            />
        </>
    );
}

export default LedgerAccounts;
