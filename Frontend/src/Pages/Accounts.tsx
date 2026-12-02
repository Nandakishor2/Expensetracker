import { useCallback, useEffect, useState } from "react";
import AddAccount from "../Components/Accounts/AddAccount";
import UpdateAccount from "../Components/Accounts/UpdateAccount";
import ListAccounts from "../Components/Accounts/ListAccounts";
import type { AccountDetails } from "../Components/Accounts/Types";
import { deleteAccountDetails, getAccountDetails } from "../API/accountAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useFinancialSourceOptions } from "../Utils/useFinancialSourceOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function Accounts() {
    const [accountDetailsList, setAccountDetailsList] = useState<AccountDetails[]>([]);
    const [selectedAccount, setSelectedAccount] = useState<AccountDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();
    const { financialSourcesMap, refreshFinancialSources } = useFinancialSourceOptions();

    const refreshAccountsTable = useCallback(async () => {
        try {
            await refreshFinancialSources();
            const responseData = await getAccountDetails({ page: 1, limit: 100 });
            setAccountDetailsList(responseData.accounts || []);
            setSelectedAccount(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(getErrorMessage(error, "Account Details could not be fetched"));
            }
            setAccountDetailsList([]);
            setSelectedAccount(null);
        }
    }, [refreshFinancialSources, showFailure]);

    const deleteAccount = useCallback(
        async (accountId: string) => {
            try {
                const responseData = await deleteAccountDetails(accountId);
                showSuccess(responseData.message || "Account is deleted", 3000);
                await refreshAccountsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Account could not be deleted"));
            }
        },
        [refreshAccountsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getAccountDetails({ page: 1, limit: 100 });
                if (active) {
                    setAccountDetailsList(responseData.accounts || []);
                    setSelectedAccount(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(getErrorMessage(error, "Account Details could not be fetched"));
                    }
                    setAccountDetailsList([]);
                    setSelectedAccount(null);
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
                <h2 className="text-base/7 font-semibold text-white">Accounts</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your accounts from here.
                </p>
            </div>
            {selectedAccount != null ? (
                <UpdateAccount
                    key={selectedAccount.id}
                    existingAccountDetails={selectedAccount}
                    refreshTableFunction={refreshAccountsTable}
                />
            ) : (
                <AddAccount refreshTableFunction={refreshAccountsTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListAccounts
                accountDetails={accountDetailsList}
                financialSourcesMap={financialSourcesMap}
                onEditAccount={(accountDetails) => setSelectedAccount(accountDetails)}
                onDeleteAccount={deleteAccount}
            />
        </>
    );
}

export default Accounts;
