import { useCallback, useEffect, useState } from "react";
import AddJournalEntry from "../Components/JournalEntries/AddJournalEntry";
import UpdateJournalEntry from "../Components/JournalEntries/UpdateJournalEntry";
import ListJournalEntries from "../Components/JournalEntries/ListJournalEntries";
import type { JournalEntryDetails } from "../Components/JournalEntries/Types";
import { deleteJournalEntry, getJournalEntries } from "../API/journalEntryAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useCounterPartyOptions } from "../Utils/useCounterPartyOptions";
import { useLedgerAccountOptions } from "../Utils/useLedgerAccountOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function JournalEntries() {
    const [journalEntries, setJournalEntries] = useState<JournalEntryDetails[]>([]);
    const [selectedJournalEntry, setSelectedJournalEntry] =
        useState<JournalEntryDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();
    const { counterPartiesMap, counterPartyOptions, refreshCounterParties } =
        useCounterPartyOptions();
    const { ledgerAccountOptions, refreshLedgerAccounts } = useLedgerAccountOptions();

    const refreshJournalEntriesTable = useCallback(async () => {
        try {
            await Promise.all([refreshCounterParties(), refreshLedgerAccounts()]);
            const responseData = await getJournalEntries({ page: 1, limit: 100 });
            setJournalEntries(responseData.journal_entries || []);
            setSelectedJournalEntry(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Journal entry details could not be fetched")
                );
            }
            setJournalEntries([]);
            setSelectedJournalEntry(null);
        }
    }, [refreshCounterParties, refreshLedgerAccounts, showFailure]);

    const handleDeleteJournalEntry = useCallback(
        async (journalEntryId: string) => {
            try {
                const responseData = await deleteJournalEntry(journalEntryId);
                showSuccess(responseData.message || "Journal entry is deleted", 3000);
                await refreshJournalEntriesTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Journal entry could not be deleted"));
            }
        },
        [refreshJournalEntriesTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getJournalEntries({ page: 1, limit: 100 });
                if (active) {
                    setJournalEntries(responseData.journal_entries || []);
                    setSelectedJournalEntry(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Journal entry details could not be fetched")
                        );
                    }
                    setJournalEntries([]);
                    setSelectedJournalEntry(null);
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
                <h2 className="text-base/7 font-semibold text-white">Journal Entries</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your journal entries from here.
                </p>
            </div>
            {selectedJournalEntry != null ? (
                <UpdateJournalEntry
                    key={selectedJournalEntry.id}
                    existingDetails={selectedJournalEntry}
                    counterPartyOptions={counterPartyOptions}
                    refreshTableFunction={refreshJournalEntriesTable}
                />
            ) : (
                <AddJournalEntry
                    counterPartyOptions={counterPartyOptions}
                    ledgerAccountOptions={ledgerAccountOptions}
                    refreshTableFunction={refreshJournalEntriesTable}
                />
            )}

            <hr className="mt-4 mb-2" />
            <ListJournalEntries
                journalEntries={journalEntries}
                counterPartiesMap={counterPartiesMap}
                onEditJournalEntry={(selected) => setSelectedJournalEntry(selected)}
                onDeleteJournalEntry={handleDeleteJournalEntry}
            />
        </>
    );
}

export default JournalEntries;
