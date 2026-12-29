import { useCallback, useEffect, useState } from "react";
import { getJournalEntryDropdown } from "../API/journalEntryAPI";
import type { JournalEntryDropdownItem } from "../Components/JournalEntries/Types";
import { isNotFoundError } from "./errorUtils";

export function useJournalEntryOptions() {
    const [journalEntries, setJournalEntries] = useState<JournalEntryDropdownItem[]>([]);

    const refreshJournalEntries = useCallback(async () => {
        try {
            const data = await getJournalEntryDropdown();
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
                const data = await getJournalEntryDropdown();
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
        journalEntriesMap[je.id] = je.name;
        journalEntryOptions[je.id] = je.name;
    });

    return {
        journalEntries,
        journalEntriesMap,
        journalEntryOptions,
        refreshJournalEntries,
    };
}
