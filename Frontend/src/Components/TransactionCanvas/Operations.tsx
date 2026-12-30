import { useEffect, useMemo, useState } from "react";
import "./Operations.css";
import { getLedgerAccounts } from "../../API/ledgerAccountAPI";
import { getCounterPartyDropdown } from "../../API/counterPartyAPI";
import { createJournalEntry } from "../../API/journalEntryAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../../Utils/errorUtils";
import { formatToISTDateInput, formatToISTDateOnly } from "../../Utils/dateUtils";
import { APPLICATION_OPTIONS, PAYMENT_METHOD_OPTIONS } from "../../Utils/transactionEnums";
import type { LedgerAccountDetails } from "../LedgerAccounts/Types";
import type { CounterPartyDropdownItem } from "../CounterParties/Types";
import type { CreateJournalEntry, JournalEntryDetails } from "../JournalEntries/Types";
import type { PostingDetails } from "../Postings/Types";
import type { Application, PaymentMethod } from "../RawTransactions/Types";
import { RiArrowDropDownLine } from "react-icons/ri";

type PostingRow = {
    rowId: string;
    chk_box: boolean;
    ledger_account_id: string;
    ledger_classification: string;
    amount: string;
};

type JournalFormState = {
    effective_date: string;
    counter_party_id: string;
    payment_method: "" | PaymentMethod;
    application: "" | Application;
    reference_id: string;
    description: string;
};

export type OperationsProps = {
    /** Existing journal entry to display in read-only mode. Omit for create mode. */
    journalEntry?: JournalEntryDetails;
    /** Postings belonging to `journalEntry` (used in read-only mode). */
    postings?: PostingDetails[];
    /** Shared ledger accounts lookup to avoid per-card fetches when rendered in a list. */
    ledgerAccounts?: LedgerAccountDetails[];
    /** Shared counter parties lookup to avoid per-card fetches when rendered in a list. */
    counterParties?: CounterPartyDropdownItem[];
    /** Shared lookup loading state when lookups are managed by a wrapper. */
    isLoadingLookups?: boolean;
    /** Initial expanded state. Defaults to `false` for existing journals and `true` for create mode. */
    defaultExpanded?: boolean;
    /** Callback invoked after a new journal is successfully created. */
    onCreated?: (journalEntry: JournalEntryDetails, postings?: PostingDetails[]) => void;
};

const RUPEE_FORMATTER = new Intl.NumberFormat("en-IN", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
});

function formatRupees(amount: number): string {
    return `₹${RUPEE_FORMATTER.format(amount)}`;
}

function createEmptyRow(index: number): PostingRow {
    return {
        rowId: `row-${Date.now()}-${index}-${Math.random().toString(36).slice(2, 7)}`,
        chk_box: false,
        ledger_account_id: "",
        ledger_classification: "",
        amount: "",
    };
}

function getDefaultJournalForm(): JournalFormState {
    return {
        effective_date: formatToISTDateInput(new Date()),
        counter_party_id: "",
        payment_method: "",
        application: "",
        reference_id: "",
        description: "",
    };
}

function toJournalFormState(entry: JournalEntryDetails): JournalFormState {
    return {
        effective_date: entry.effective_date,
        counter_party_id: entry.counter_party_id ?? "",
        payment_method: entry.payment_method,
        application: entry.application,
        reference_id: entry.reference_id ?? "",
        description: entry.description,
    };
}

function toPostingRows(
    postings: PostingDetails[],
    accountsById: Map<string, LedgerAccountDetails>
): PostingRow[] {
    return postings.map((posting) => ({
        rowId: posting.id,
        chk_box: false,
        ledger_account_id: posting.ledger_account_id,
        ledger_classification:
            accountsById.get(posting.ledger_account_id)?.ledger_classification ?? "",
        amount: Number(posting.amount_minor).toFixed(2),
    }));
}

function Operations({
    journalEntry,
    postings = [],
    ledgerAccounts: externalLedgerAccounts,
    counterParties: externalCounterParties,
    isLoadingLookups: externalIsLoadingLookups,
    defaultExpanded,
    onCreated,
}: OperationsProps) {
    const isReadOnly = Boolean(journalEntry);
    const idPrefix = journalEntry ? `journal-${journalEntry.id}` : "journal-new";

    const { showSuccess, showFailure } = useAPIResponse();
    const [fetchedLedgerAccounts, setFetchedLedgerAccounts] = useState<LedgerAccountDetails[]>([]);
    const [fetchedCounterParties, setFetchedCounterParties] = useState<CounterPartyDropdownItem[]>([]);
    const [isFetchingLookups, setIsFetchingLookups] = useState(
        externalLedgerAccounts === undefined || externalCounterParties === undefined
    );
    const [isSaving, setIsSaving] = useState(false);
    const [isExpanded, setIsExpanded] = useState(defaultExpanded ?? !isReadOnly);

    const [draftJournalForm, setDraftJournalForm] = useState<JournalFormState>(getDefaultJournalForm);
    const [draftPostingRows, setDraftPostingRows] = useState<PostingRow[]>(() => [
        createEmptyRow(1),
        createEmptyRow(2),
    ]);

    const hasExternalLookups =
        externalLedgerAccounts !== undefined && externalCounterParties !== undefined;

    useEffect(() => {
        if (hasExternalLookups) return;

        let active = true;

        async function fetchLookups() {
            setIsFetchingLookups(true);
            const [ledgerResult, counterPartyResult] = await Promise.allSettled([
                getLedgerAccounts({ page: 1, limit: 100 }),
                getCounterPartyDropdown(),
            ]);

            if (!active) return;

            if (ledgerResult.status === "fulfilled") {
                setFetchedLedgerAccounts(ledgerResult.value.ledger_accounts || []);
            } else {
                if (!isNotFoundError(ledgerResult.reason)) {
                    showFailure(
                        getErrorMessage(ledgerResult.reason, "Failed to load ledger accounts")
                    );
                }
                setFetchedLedgerAccounts([]);
            }

            if (counterPartyResult.status === "fulfilled") {
                setFetchedCounterParties(counterPartyResult.value.counter_parties || []);
            } else {
                if (!isNotFoundError(counterPartyResult.reason)) {
                    showFailure(
                        getErrorMessage(counterPartyResult.reason, "Failed to load counter parties")
                    );
                }
                setFetchedCounterParties([]);
            }

            setIsFetchingLookups(false);
        }

        void fetchLookups();
        return () => {
            active = false;
        };
    }, [hasExternalLookups, showFailure]);

    const allLedgerAccounts = useMemo(
        () => externalLedgerAccounts ?? fetchedLedgerAccounts,
        [externalLedgerAccounts, fetchedLedgerAccounts]
    );
    const counterParties = externalCounterParties ?? fetchedCounterParties;
    const isLoadingLookups = externalIsLoadingLookups ?? (hasExternalLookups ? false : isFetchingLookups);

    const ledgerAccountsById = useMemo(
        () => new Map(allLedgerAccounts.map((acc) => [acc.id, acc])),
        [allLedgerAccounts]
    );

    const ledgerOptions = useMemo(
        () =>
            isReadOnly
                ? allLedgerAccounts
                : allLedgerAccounts.filter((acc) => acc.is_active !== false),
        [allLedgerAccounts, isReadOnly]
    );

    const journalForm = useMemo(
        () => (journalEntry ? toJournalFormState(journalEntry) : draftJournalForm),
        [journalEntry, draftJournalForm]
    );

    const postingRows = useMemo(
        () => (journalEntry ? toPostingRows(postings, ledgerAccountsById) : draftPostingRows),
        [journalEntry, postings, ledgerAccountsById, draftPostingRows]
    );

    const allChecked =
        !isReadOnly && postingRows.length > 0 && postingRows.every((row) => row.chk_box);
    const hasCheckedRows = !isReadOnly && postingRows.some((row) => row.chk_box);

    const handleJournalChange = (
        e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>
    ) => {
        if (isReadOnly) return;
        const { name, value } = e.target;
        setDraftJournalForm((prev) => ({ ...prev, [name]: value }));
    };

    const handleToggleAll = (e: React.ChangeEvent<HTMLInputElement>) => {
        if (isReadOnly) return;
        const checked = e.target.checked;
        setDraftPostingRows((prev) => prev.map((row) => ({ ...row, chk_box: checked })));
    };

    const handleToggleRow = (rowId: string, checked: boolean) => {
        if (isReadOnly) return;
        setDraftPostingRows((prev) =>
            prev.map((row) => (row.rowId === rowId ? { ...row, chk_box: checked } : row))
        );
    };

    const handleRowAccountChange = (rowId: string, newAccountId: string) => {
        if (isReadOnly) return;
        const selectedAccount = ledgerAccountsById.get(newAccountId);
        setDraftPostingRows((prev) =>
            prev.map((row) =>
                row.rowId === rowId
                    ? {
                          ...row,
                          ledger_account_id: newAccountId,
                          ledger_classification: selectedAccount?.ledger_classification ?? "",
                      }
                    : row
            )
        );
    };

    const handleRowAmountChange = (rowId: string, value: string) => {
        if (isReadOnly) return;
        setDraftPostingRows((prev) =>
            prev.map((row) => (row.rowId === rowId ? { ...row, amount: value } : row))
        );
    };

    const handleAddRow = () => {
        if (isReadOnly) return;
        setDraftPostingRows((prev) => [...prev, createEmptyRow(prev.length + 1)]);
    };

    const handleDeleteRows = () => {
        if (isReadOnly) return;
        setDraftPostingRows((prev) => prev.filter((row) => !row.chk_box));
    };

    const { debitPaise, creditPaise } = postingRows.reduce(
        (acc, row) => {
            const val = Number.parseFloat(row.amount);
            if (Number.isFinite(val)) {
                const paise = Math.round(val * 100);
                if (paise > 0) acc.debitPaise += paise;
                if (paise < 0) acc.creditPaise += Math.abs(paise);
            }
            return acc;
        },
        { debitPaise: 0, creditPaise: 0 }
    );

    const debitTotal = debitPaise / 100;
    const creditTotal = creditPaise / 100;
    const differencePaise = debitPaise - creditPaise;
    const difference = differencePaise / 100;
    const transactionAmount = Math.max(debitTotal, creditTotal);
    const isBalanced =
        postingRows.length >= 2 && debitPaise > 0 && creditPaise > 0 && differencePaise === 0;

    const handleSave = async () => {
        if (isReadOnly) return;

        if (!draftJournalForm.effective_date) {
            showFailure("Please select an effective date.");
            return;
        }
        if (!draftJournalForm.payment_method) {
            showFailure("Please select a payment method.");
            return;
        }
        if (!draftJournalForm.application) {
            showFailure("Please select an application.");
            return;
        }
        if (!draftJournalForm.description.trim()) {
            showFailure("Please enter a description.");
            return;
        }
        if (draftPostingRows.length < 2) {
            showFailure("At least 2 posting rows are required.");
            return;
        }

        const parsedPostings: { ledger_account_id: string; amount_minor: number }[] = [];
        for (let i = 0; i < draftPostingRows.length; i += 1) {
            const row = draftPostingRows[i];
            if (!row.ledger_account_id) {
                showFailure(`Please select a ledger account in row ${i + 1}.`);
                return;
            }
            const amount = Number.parseFloat(row.amount);
            if (!Number.isFinite(amount) || Math.round(amount * 100) === 0) {
                showFailure(`Please enter a valid non-zero amount in row ${i + 1}.`);
                return;
            }
            parsedPostings.push({
                ledger_account_id: row.ledger_account_id,
                amount_minor: Number(amount.toFixed(2)),
            });
        }

        if (differencePaise !== 0) {
            showFailure("Total Debit and Credit must balance (Difference must be 0.00).");
            return;
        }

        const payload: CreateJournalEntry = {
            effective_date: draftJournalForm.effective_date,
            counter_party_id: draftJournalForm.counter_party_id || null,
            payment_method: draftJournalForm.payment_method,
            application: draftJournalForm.application,
            description: draftJournalForm.description.trim(),
            reference_id: draftJournalForm.reference_id.trim()
                ? draftJournalForm.reference_id.trim()
                : null,
            postings: parsedPostings,
        };

        setIsSaving(true);
        try {
            const res = await createJournalEntry(payload);
            showSuccess(res.message || "Journal entry created successfully.", 3000);
            setDraftJournalForm(getDefaultJournalForm());
            setDraftPostingRows([createEmptyRow(1), createEmptyRow(2)]);
            onCreated?.(res.journal_entry, res.postings);
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create journal entry"));
        } finally {
            setIsSaving(false);
        }
    };

    const summaryDescription = journalForm.description.trim() || "New Journal";
    const controlsDisabled = isReadOnly || isSaving;

    return (
        <div className="operations">
            <div className={`transactions ${isExpanded ? "" : "transactions_collapsed"}`}>
                <div className={`journal ${isExpanded ? "" : "journal_collapsed"}`}>
                    <button
                        type="button"
                        className="journal-title-group"
                        aria-expanded={isExpanded}
                        aria-controls={`${idPrefix}-details`}
                        onClick={() => setIsExpanded((prev) => !prev)}
                    >
                        {isExpanded ? (
                            <span className="journal_heading_group">
                                <h2 className="journal_heading">
                                    {isReadOnly ? "Journal" : "New Journal"}
                                </h2>
                                {isReadOnly && (
                                    <span className="journal_date_badge">
                                        {formatToISTDateOnly(journalForm.effective_date)}
                                    </span>
                                )}
                            </span>
                        ) : (
                            <span className="journal_collapsed_summary">
                                <span className="journal_summary_description">
                                    {summaryDescription}
                                </span>
                                <span className="journal_summary_amount">
                                    {formatRupees(transactionAmount)}
                                </span>
                            </span>
                        )}
                        <RiArrowDropDownLine
                            className={`icon_expand ${isExpanded ? "icon_expand_open" : ""}`}
                        />
                    </button>

                    {isExpanded && (
                        <div className="journal-input-group">
                            <span className="journal_field">
                                <label htmlFor={`${idPrefix}-date`} className="journal_label">
                                    Date
                                </label>
                                <input
                                    id={`${idPrefix}-date`}
                                    name="effective_date"
                                    type="date"
                                    className="journal_control"
                                    value={journalForm.effective_date}
                                    onChange={handleJournalChange}
                                    disabled={controlsDisabled}
                                />
                            </span>
                            <span className="journal_field">
                                <label
                                    htmlFor={`${idPrefix}-counter-party`}
                                    className="journal_label"
                                >
                                    Counter Party
                                </label>
                                <select
                                    id={`${idPrefix}-counter-party`}
                                    name="counter_party_id"
                                    className="journal_control"
                                    value={journalForm.counter_party_id}
                                    onChange={handleJournalChange}
                                    disabled={controlsDisabled || isLoadingLookups}
                                >
                                    <option value="">None / Optional</option>
                                    {counterParties.map((cp) => (
                                        <option key={cp.id} value={cp.id}>
                                            {cp.name}
                                        </option>
                                    ))}
                                    {isReadOnly &&
                                        journalForm.counter_party_id &&
                                        !counterParties.some(
                                            (cp) => cp.id === journalForm.counter_party_id
                                        ) && (
                                            <option value={journalForm.counter_party_id}>
                                                {journalForm.counter_party_id}
                                            </option>
                                        )}
                                </select>
                            </span>
                            <span className="journal_field">
                                <label
                                    htmlFor={`${idPrefix}-payment-method`}
                                    className="journal_label"
                                >
                                    Payment Method
                                </label>
                                <select
                                    id={`${idPrefix}-payment-method`}
                                    name="payment_method"
                                    className="journal_control"
                                    value={journalForm.payment_method}
                                    onChange={handleJournalChange}
                                    disabled={controlsDisabled}
                                >
                                    <option value="">Select Method</option>
                                    {Object.entries(PAYMENT_METHOD_OPTIONS).map(
                                        ([value, label]) => (
                                            <option key={value} value={value}>
                                                {label}
                                            </option>
                                        )
                                    )}
                                </select>
                            </span>
                            <span className="journal_field">
                                <label
                                    htmlFor={`${idPrefix}-application`}
                                    className="journal_label"
                                >
                                    Application
                                </label>
                                <select
                                    id={`${idPrefix}-application`}
                                    name="application"
                                    className="journal_control"
                                    value={journalForm.application}
                                    onChange={handleJournalChange}
                                    disabled={controlsDisabled}
                                >
                                    <option value="">Select App</option>
                                    {Object.entries(APPLICATION_OPTIONS).map(([value, label]) => (
                                        <option key={value} value={value}>
                                            {label}
                                        </option>
                                    ))}
                                </select>
                            </span>
                            <span className="journal_field">
                                <label
                                    htmlFor={`${idPrefix}-reference-id`}
                                    className="journal_label"
                                >
                                    Reference ID
                                </label>
                                <input
                                    id={`${idPrefix}-reference-id`}
                                    name="reference_id"
                                    type="text"
                                    placeholder={isReadOnly ? "—" : "Optional Ref #"}
                                    className="journal_control"
                                    value={journalForm.reference_id}
                                    onChange={handleJournalChange}
                                    disabled={controlsDisabled}
                                />
                            </span>
                            <span className="journal_field journal_field_wide">
                                <label
                                    htmlFor={`${idPrefix}-description`}
                                    className="journal_label"
                                >
                                    Description
                                </label>
                                <textarea
                                    id={`${idPrefix}-description`}
                                    name="description"
                                    placeholder="Notes or transaction description..."
                                    className="journal_control journal_textarea"
                                    value={journalForm.description}
                                    onChange={handleJournalChange}
                                    disabled={controlsDisabled}
                                />
                            </span>
                        </div>
                    )}
                </div>

                {isExpanded && (
                    <div id={`${idPrefix}-details`} className="postings">
                        <h2 className="postings_heading">Postings</h2>
                        <div className="posting_content">
                            <div className="posting_table_section">
                                {!isReadOnly && (
                                    <div className="posting_table_controllers">
                                        <button
                                            type="button"
                                            className="posting_btn posting_btn_add"
                                            onClick={handleAddRow}
                                            disabled={isSaving}
                                        >
                                            + Add Row
                                        </button>
                                        <button
                                            type="button"
                                            className="posting_btn posting_btn_delete"
                                            onClick={handleDeleteRows}
                                            disabled={!hasCheckedRows || isSaving}
                                        >
                                            Delete
                                        </button>
                                        <button
                                            type="button"
                                            className="posting_btn posting_btn_save"
                                            onClick={handleSave}
                                            disabled={!isBalanced || isSaving}
                                        >
                                            {isSaving ? "Saving..." : "Save"}
                                        </button>
                                    </div>
                                )}

                                <div className="posting_table_wrapper">
                                    <table className="posting_table">
                                        <thead className="posting_thead">
                                            <tr className="posting_tr">
                                                {!isReadOnly && (
                                                    <th className="posting_th posting_th_check">
                                                        <input
                                                            type="checkbox"
                                                            aria-label="Select all posting rows"
                                                            className="posting_checkbox"
                                                            checked={allChecked}
                                                            onChange={handleToggleAll}
                                                        />
                                                    </th>
                                                )}
                                                <th className="posting_th posting_th_account">
                                                    Ledger Account
                                                </th>
                                                <th className="posting_th posting_th_classification">
                                                    Classification
                                                </th>
                                                <th className="posting_th posting_th_amount">
                                                    Amount (₹)
                                                </th>
                                            </tr>
                                        </thead>
                                        <tbody className="posting_tbody">
                                            {postingRows.length === 0 ? (
                                                <tr className="posting_tr">
                                                    <td
                                                        colSpan={isReadOnly ? 3 : 4}
                                                        className="posting_empty_cell"
                                                    >
                                                        {isReadOnly
                                                            ? "No postings recorded for this journal."
                                                            : 'No posting rows. Click "+ Add Row" to add an entry.'}
                                                    </td>
                                                </tr>
                                            ) : (
                                                postingRows.map((row) => (
                                                    <tr key={row.rowId} className="posting_tr">
                                                        {!isReadOnly && (
                                                            <td className="posting_td posting_td_check">
                                                                <input
                                                                    type="checkbox"
                                                                    aria-label="Select posting row"
                                                                    className="posting_checkbox"
                                                                    checked={row.chk_box}
                                                                    onChange={(e) =>
                                                                        handleToggleRow(
                                                                            row.rowId,
                                                                            e.target.checked
                                                                        )
                                                                    }
                                                                />
                                                            </td>
                                                        )}
                                                        <td className="posting_td">
                                                            <select
                                                                className="posting_select"
                                                                value={row.ledger_account_id}
                                                                onChange={(e) =>
                                                                    handleRowAccountChange(
                                                                        row.rowId,
                                                                        e.target.value
                                                                    )
                                                                }
                                                                disabled={
                                                                    controlsDisabled ||
                                                                    isLoadingLookups
                                                                }
                                                            >
                                                                <option value="">
                                                                    {isLoadingLookups
                                                                        ? "Loading accounts..."
                                                                        : "Select Account"}
                                                                </option>
                                                                {ledgerOptions.map((acc) => (
                                                                    <option
                                                                        key={acc.id}
                                                                        value={acc.id}
                                                                    >
                                                                        {acc.name} (
                                                                        {acc.currency_code})
                                                                    </option>
                                                                ))}
                                                                {isReadOnly &&
                                                                    row.ledger_account_id &&
                                                                    !ledgerOptions.some(
                                                                        (acc) =>
                                                                            acc.id ===
                                                                            row.ledger_account_id
                                                                    ) && (
                                                                        <option
                                                                            value={
                                                                                row.ledger_account_id
                                                                            }
                                                                        >
                                                                            {row.ledger_account_id}
                                                                        </option>
                                                                    )}
                                                            </select>
                                                        </td>
                                                        <td className="posting_td">
                                                            {row.ledger_classification ? (
                                                                <span className="ledger_classification">
                                                                    {row.ledger_classification}
                                                                </span>
                                                            ) : (
                                                                <span className="posting_placeholder">
                                                                    —
                                                                </span>
                                                            )}
                                                        </td>
                                                        <td className="posting_td">
                                                            <input
                                                                type="number"
                                                                step="0.01"
                                                                placeholder="0.00 (+Debit / -Credit)"
                                                                className="posting_amount_input"
                                                                value={row.amount}
                                                                onChange={(e) =>
                                                                    handleRowAmountChange(
                                                                        row.rowId,
                                                                        e.target.value
                                                                    )
                                                                }
                                                                disabled={controlsDisabled}
                                                            />
                                                        </td>
                                                    </tr>
                                                ))
                                            )}
                                        </tbody>
                                    </table>
                                </div>
                            </div>

                            <div
                                className={`posting_dashboard_wrapper ${
                                    isReadOnly ? "posting_dashboard_wrapper_readonly" : ""
                                }`}
                            >
                                <div className="posting_dashboard">
                                    <span className="dashboard_card">
                                        <h2 className="dashboard_label">Difference</h2>
                                        <p
                                            className={`dashboard_value ${
                                                differencePaise === 0
                                                    ? "dashboard_value_balanced"
                                                    : "dashboard_value_unbalanced"
                                            }`}
                                        >
                                            {difference.toFixed(2)}
                                        </p>
                                    </span>

                                    <span className="dashboard_card">
                                        <h2 className="dashboard_label">Credit</h2>
                                        <p className="dashboard_value">{creditTotal.toFixed(2)}</p>
                                    </span>

                                    <span className="dashboard_card">
                                        <h2 className="dashboard_label">Debit</h2>
                                        <p className="dashboard_value">{debitTotal.toFixed(2)}</p>
                                    </span>
                                </div>
                            </div>
                        </div>
                    </div>
                )}
            </div>
        </div>
    );
}

export default Operations;
