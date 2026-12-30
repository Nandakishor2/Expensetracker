import { useCallback, useEffect, useMemo, useState } from "react";
import "./Operations.css";
import Operations from "./Operations";
import { getJournalEntries } from "../../API/journalEntryAPI";
import { getPostings } from "../../API/postingAPI";
import { getLedgerAccounts } from "../../API/ledgerAccountAPI";
import { getCounterPartyDropdown } from "../../API/counterPartyAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../../Utils/errorUtils";
import type { JournalEntryDetails } from "../JournalEntries/Types";
import type { PostingDetails } from "../Postings/Types";
import type { LedgerAccountDetails } from "../LedgerAccounts/Types";
import type { CounterPartyDropdownItem } from "../CounterParties/Types";

const PAGE_LIMIT = 100;

async function fetchAllPages<T>(
    fetchPage: (params: { page: number; limit: number }) => Promise<T[]>
): Promise<T[]> {
    const allItems: T[] = [];
    let page = 1;

    while (true) {
        try {
            const batch = await fetchPage({ page, limit: PAGE_LIMIT });
            allItems.push(...batch);
            if (batch.length < PAGE_LIMIT) {
                break;
            }
            page += 1;
        } catch (error: unknown) {
            if (isNotFoundError(error)) {
                break;
            }
            throw error;
        }
    }

    return allItems;
}

function sortJournalsNewestFirst(entries: JournalEntryDetails[]): JournalEntryDetails[] {
    return [...entries].sort((a, b) => {
        const dateDiff = b.effective_date.localeCompare(a.effective_date);
        if (dateDiff !== 0) return dateDiff;
        return b.created_at.localeCompare(a.created_at);
    });
}

function JournalCanvas() {
    const { showFailure } = useAPIResponse();
    const [journalEntries, setJournalEntries] = useState<JournalEntryDetails[]>([]);
    const [postings, setPostings] = useState<PostingDetails[]>([]);
    const [ledgerAccounts, setLedgerAccounts] = useState<LedgerAccountDetails[]>([]);
    const [counterParties, setCounterParties] = useState<CounterPartyDropdownItem[]>([]);
    const [isLoading, setIsLoading] = useState(true);
    const [showCreateForm, setShowCreateForm] = useState(false);

    const loadAllData = useCallback(async () => {
        setIsLoading(true);
        const [journalsResult, postingsResult, ledgerResult, counterPartyResult] =
            await Promise.allSettled([
                fetchAllPages(async (params) => {
                    const res = await getJournalEntries(params);
                    return res.journal_entries ?? [];
                }),
                fetchAllPages(async (params) => {
                    const res = await getPostings(params);
                    return res.postings ?? [];
                }),
                fetchAllPages(async (params) => {
                    const res = await getLedgerAccounts(params);
                    return res.ledger_accounts ?? [];
                }),
                getCounterPartyDropdown(),
            ]);

        if (journalsResult.status === "fulfilled") {
            setJournalEntries(sortJournalsNewestFirst(journalsResult.value));
        } else {
            showFailure(getErrorMessage(journalsResult.reason, "Failed to load journal entries"));
            setJournalEntries([]);
        }

        if (postingsResult.status === "fulfilled") {
            setPostings(postingsResult.value);
        } else {
            showFailure(getErrorMessage(postingsResult.reason, "Failed to load postings"));
            setPostings([]);
        }

        if (ledgerResult.status === "fulfilled") {
            setLedgerAccounts(ledgerResult.value);
        } else {
            showFailure(getErrorMessage(ledgerResult.reason, "Failed to load ledger accounts"));
            setLedgerAccounts([]);
        }

        if (counterPartyResult.status === "fulfilled") {
            setCounterParties(counterPartyResult.value.counter_parties ?? []);
        } else if (!isNotFoundError(counterPartyResult.reason)) {
            showFailure(
                getErrorMessage(counterPartyResult.reason, "Failed to load counter parties")
            );
            setCounterParties([]);
        } else {
            setCounterParties([]);
        }

        setIsLoading(false);
    }, [showFailure]);

    useEffect(() => {
        let active = true;
        async function init() {
            if (active) {
                await loadAllData();
            }
        }
        void init();
        return () => {
            active = false;
        };
    }, [loadAllData]);

    const postingsByJournal = useMemo(() => {
        const grouped = new Map<string, PostingDetails[]>();
        for (const posting of postings) {
            const list = grouped.get(posting.journal_entry_id);
            if (list) {
                list.push(posting);
            } else {
                grouped.set(posting.journal_entry_id, [posting]);
            }
        }
        return grouped;
    }, [postings]);

    const handleJournalCreated = useCallback(
        (createdJournal: JournalEntryDetails, createdPostings?: PostingDetails[]) => {
            setJournalEntries((prev) => sortJournalsNewestFirst([createdJournal, ...prev]));
            if (createdPostings && createdPostings.length > 0) {
                setPostings((prev) => [...createdPostings, ...prev]);
            } else {
                void loadAllData();
            }
            setShowCreateForm(false);
        },
        [loadAllData]
    );

    return (
        <div className="journal_canvas">
            <div className="journal_canvas_header">
                <div className="journal_canvas_title_group">
                    <h1 className="journal_canvas_title">Journals</h1>
                    <span className="journal_canvas_count">{journalEntries.length}</span>
                </div>
                <div className="journal_canvas_actions">
                    <button
                        type="button"
                        className="journal_canvas_btn journal_canvas_btn_secondary"
                        onClick={() => void loadAllData()}
                        disabled={isLoading}
                    >
                        {isLoading ? "Refreshing..." : "Refresh"}
                    </button>
                    <button
                        type="button"
                        className="journal_canvas_btn journal_canvas_btn_primary"
                        onClick={() => setShowCreateForm((prev) => !prev)}
                    >
                        {showCreateForm ? "Close" : "+ New Journal"}
                    </button>
                </div>
            </div>

            {showCreateForm && (
                <div className="journal_canvas_create">
                    <Operations
                        ledgerAccounts={ledgerAccounts}
                        counterParties={counterParties}
                        isLoadingLookups={isLoading}
                        defaultExpanded
                        onCreated={handleJournalCreated}
                    />
                </div>
            )}

            <div className="journal_canvas_list">
                {isLoading && journalEntries.length === 0 ? (
                    <div className="journal_canvas_state">Loading journals...</div>
                ) : journalEntries.length === 0 ? (
                    <div className="journal_canvas_state">
                        No journals found. Click &quot;+ New Journal&quot; to create one.
                    </div>
                ) : (
                    journalEntries.map((entry) => (
                        <Operations
                            key={entry.id}
                            journalEntry={entry}
                            postings={postingsByJournal.get(entry.id) ?? []}
                            ledgerAccounts={ledgerAccounts}
                            counterParties={counterParties}
                            isLoadingLookups={isLoading}
                            defaultExpanded={false}
                        />
                    ))
                )}
            </div>
        </div>
    );
}

export default JournalCanvas;
