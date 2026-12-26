import { useCallback, useEffect, useState } from "react";
import { getLedgerAccounts } from "../API/ledgerAccountAPI";
import type { LedgerAccountDetails } from "../Components/LedgerAccounts/Types";
import { isNotFoundError } from "./errorUtils";

export function useLedgerAccountOptions() {
    const [ledgerAccounts, setLedgerAccounts] = useState<LedgerAccountDetails[]>([]);

    const refreshLedgerAccounts = useCallback(async () => {
        try {
            const data = await getLedgerAccounts({ page: 1, limit: 100 });
            setLedgerAccounts(data.ledger_accounts || []);
        } catch (err: unknown) {
            if (!isNotFoundError(err)) {
                console.error("Failed to fetch ledger accounts", err);
            }
            setLedgerAccounts([]);
        }
    }, []);

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const data = await getLedgerAccounts({ page: 1, limit: 100 });
                if (active) {
                    setLedgerAccounts(data.ledger_accounts || []);
                }
            } catch (err: unknown) {
                if (!isNotFoundError(err)) {
                    console.error("Failed to fetch ledger accounts", err);
                }
                if (active) {
                    setLedgerAccounts([]);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, []);

    const ledgerAccountsMap: Record<string, string> = {};
    const ledgerAccountOptions: Record<string, string> = { "": "Select Ledger Account" };

    ledgerAccounts.forEach((la) => {
        const label = `${la.ledger_classification} - ${la.name} (${la.currency_code})`;
        ledgerAccountsMap[la.id] = label;
        ledgerAccountOptions[la.id] = label;
    });

    return {
        ledgerAccounts,
        ledgerAccountsMap,
        ledgerAccountOptions,
        refreshLedgerAccounts,
    };
}
