import { useCallback, useEffect, useState } from "react";
import { getJournalEntries } from "../API/journalEntryAPI";
import type { JournalEntryDetails } from "../Components/JournalEntries/Types";
import { isNotFoundError } from "./errorUtils";

export function useJournalEntryOptions() {
    const [journalEntries, setJournalEntries] = useState<JournalEntryDetails[]>([]);

    const refreshJournalEntries = useCallback(async () => {
        try {
            const data = await getJournalEntries({ page: 1, limit: 100 });
            setJournalEntries(data.journal_entries || []);
        } catch (err: unknown) {
            if (!isNotFoundError(err)) {
                console.error("Failed to fetch journal entries", err);
            }
            setJournalEntries([]);
        }
    }, []);

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const data = await getJournalEntries({ page: 1, limit: 100 });
                if (active) {
                    setJournalEntries(data.journal_entries || []);
                }
            } catch (err: unknown) {
                if (!isNotFoundError(err)) {
                    console.error("Failed to fetch journal entries", err);
                }
                if (active) {
                    setJournalEntries([]);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, []);

    const journalEntriesMap: Record<string, string> = {};
    const journalEntryOptions: Record<string, string> = { "": "Select Journal Entry" };

    journalEntries.forEach((je) => {
        const refPart = je.reference_id ? ` - ${je.reference_id}` : "";
        const label = `${je.effective_date} (${je.payment_method}${refPart})`;
        journalEntriesMap[je.id] = label;
        journalEntryOptions[je.id] = label;
    });

    return {
        journalEntries,
        journalEntriesMap,
        journalEntryOptions,
        refreshJournalEntries,
    };
}
