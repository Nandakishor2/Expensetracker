import { useCallback, useEffect, useState } from "react";
import AddPosting from "../Components/Postings/AddPosting";
import UpdatePosting from "../Components/Postings/UpdatePosting";
import ListPostings from "../Components/Postings/ListPostings";
import type { PostingDetails } from "../Components/Postings/Types";
import { deletePosting, getPostings } from "../API/postingAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useJournalEntryOptions } from "../Utils/useJournalEntryOptions";
import { useLedgerAccountOptions } from "../Utils/useLedgerAccountOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function Postings() {
    const [postings, setPostings] = useState<PostingDetails[]>([]);
    const [selectedPosting, setSelectedPosting] = useState<PostingDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();
    const { journalEntriesMap, journalEntryOptions, refreshJournalEntries } =
        useJournalEntryOptions();
    const { ledgerAccountsMap, ledgerAccountOptions, refreshLedgerAccounts } =
        useLedgerAccountOptions();

    const refreshPostingsTable = useCallback(async () => {
        try {
            await Promise.all([refreshJournalEntries(), refreshLedgerAccounts()]);
            const responseData = await getPostings({ page: 1, limit: 100 });
            setPostings(responseData.postings || []);
            setSelectedPosting(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(getErrorMessage(error, "Posting details could not be fetched"));
            }
            setPostings([]);
            setSelectedPosting(null);
        }
    }, [refreshJournalEntries, refreshLedgerAccounts, showFailure]);

    const handleDeletePosting = useCallback(
        async (postingId: string) => {
            try {
                const responseData = await deletePosting(postingId);
                showSuccess(responseData.message || "Posting is deleted", 3000);
                await refreshPostingsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Posting could not be deleted"));
            }
        },
        [refreshPostingsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getPostings({ page: 1, limit: 100 });
                if (active) {
                    setPostings(responseData.postings || []);
                    setSelectedPosting(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Posting details could not be fetched")
                        );
                    }
                    setPostings([]);
                    setSelectedPosting(null);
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
                <h2 className="text-base/7 font-semibold text-white">Postings</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your postings from here.
                </p>
            </div>
            {selectedPosting != null ? (
                <UpdatePosting
                    key={selectedPosting.id}
                    existingDetails={selectedPosting}
                    journalEntryOptions={journalEntryOptions}
                    ledgerAccountOptions={ledgerAccountOptions}
                    refreshTableFunction={refreshPostingsTable}
                />
            ) : (
                <AddPosting
                    journalEntryOptions={journalEntryOptions}
                    ledgerAccountOptions={ledgerAccountOptions}
                    refreshTableFunction={refreshPostingsTable}
                />
            )}

            <hr className="mt-4 mb-2" />
            <ListPostings
                postings={postings}
                journalEntriesMap={journalEntriesMap}
                ledgerAccountsMap={ledgerAccountsMap}
                onEditPosting={(selected) => setSelectedPosting(selected)}
                onDeletePosting={handleDeletePosting}
            />
        </>
    );
}

export default Postings;
