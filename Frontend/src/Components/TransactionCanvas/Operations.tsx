import { useEffect, useState } from "react";
import "./Operations.css";
import { getLedgerAccounts } from "../../API/ledgerAccountAPI";
import { getCounterPartyDropdown } from "../../API/counterPartyAPI";
import { createJournalEntry } from "../../API/journalEntryAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../../Utils/errorUtils";
import { formatToISTDateInput } from "../../Utils/dateUtils";
import { APPLICATION_OPTIONS, PAYMENT_METHOD_OPTIONS } from "../../Utils/transactionEnums";
import type { LedgerAccountDetails } from "../LedgerAccounts/Types";
import type { CounterPartyDropdownItem } from "../CounterParties/Types";
import type { CreateJournalEntry } from "../JournalEntries/Types";
import type { Application, PaymentMethod } from "../RawTransactions/Types";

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

function Operations() {
    const { showSuccess, showFailure } = useAPIResponse();
    const [ledgerAccounts, setLedgerAccounts] = useState<LedgerAccountDetails[]>([]);
    const [counterParties, setCounterParties] = useState<CounterPartyDropdownItem[]>([]);
    const [isLoadingLookups, setIsLoadingLookups] = useState(true);
    const [isSaving, setIsSaving] = useState(false);

    const [journalForm, setJournalForm] = useState<JournalFormState>(getDefaultJournalForm);
    const [postingRows, setPostingRows] = useState<PostingRow[]>(() => [
        createEmptyRow(1),
        createEmptyRow(2),
    ]);

    useEffect(() => {
        let active = true;

        async function fetchLookups() {
            setIsLoadingLookups(true);
            const [ledgerResult, counterPartyResult] = await Promise.allSettled([
                getLedgerAccounts({ page: 1, limit: 100 }),
                getCounterPartyDropdown(),
            ]);

            if (!active) return;

            if (ledgerResult.status === "fulfilled") {
                const items = ledgerResult.value.ledger_accounts || [];
                setLedgerAccounts(items.filter((acc) => acc.is_active !== false));
            } else {
                if (!isNotFoundError(ledgerResult.reason)) {
                    showFailure(
                        getErrorMessage(ledgerResult.reason, "Failed to load ledger accounts")
                    );
                }
                setLedgerAccounts([]);
            }

            if (counterPartyResult.status === "fulfilled") {
                setCounterParties(counterPartyResult.value.counter_parties || []);
            } else {
                if (!isNotFoundError(counterPartyResult.reason)) {
                    showFailure(
                        getErrorMessage(counterPartyResult.reason, "Failed to load counter parties")
                    );
                }
                setCounterParties([]);
            }

            setIsLoadingLookups(false);
        }

        void fetchLookups();
        return () => {
            active = false;
        };
    }, [showFailure]);

    const allChecked = postingRows.length > 0 && postingRows.every((row) => row.chk_box);
    const hasCheckedRows = postingRows.some((row) => row.chk_box);

    const handleJournalChange = (
        e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>
    ) => {
        const { name, value } = e.target;
        setJournalForm((prev) => ({ ...prev, [name]: value }));
    };

    const handleToggleAll = (e: React.ChangeEvent<HTMLInputElement>) => {
        const checked = e.target.checked;
        setPostingRows((prev) => prev.map((row) => ({ ...row, chk_box: checked })));
    };

    const handleToggleRow = (rowId: string, checked: boolean) => {
        setPostingRows((prev) =>
            prev.map((row) => (row.rowId === rowId ? { ...row, chk_box: checked } : row))
        );
    };

    const handleRowAccountChange = (rowId: string, newAccountId: string) => {
        const selectedAccount = ledgerAccounts.find((acc) => acc.id === newAccountId);
        setPostingRows((prev) =>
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
        setPostingRows((prev) =>
            prev.map((row) => (row.rowId === rowId ? { ...row, amount: value } : row))
        );
    };

    const handleAddRow = () => {
        setPostingRows((prev) => [...prev, createEmptyRow(prev.length + 1)]);
    };

    const handleDeleteRows = () => {
        setPostingRows((prev) => prev.filter((row) => !row.chk_box));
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
    const isBalanced =
        postingRows.length >= 2 && debitPaise > 0 && creditPaise > 0 && differencePaise === 0;

    const handleSave = async () => {
        if (!journalForm.effective_date) {
            showFailure("Please select an effective date.");
            return;
        }
        if (!journalForm.payment_method) {
            showFailure("Please select a payment method.");
            return;
        }
        if (!journalForm.application) {
            showFailure("Please select an application.");
            return;
        }
        if (!journalForm.description.trim()) {
            showFailure("Please enter a description.");
            return;
        }
        if (postingRows.length < 2) {
            showFailure("At least 2 posting rows are required.");
            return;
        }

        const parsedPostings: { ledger_account_id: string; amount_minor: number }[] = [];
        for (let i = 0; i < postingRows.length; i += 1) {
            const row = postingRows[i];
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
            effective_date: journalForm.effective_date,
            counter_party_id: journalForm.counter_party_id || null,
            payment_method: journalForm.payment_method,
            application: journalForm.application,
            description: journalForm.description.trim(),
            reference_id: journalForm.reference_id.trim() ? journalForm.reference_id.trim() : null,
            postings: parsedPostings,
        };

        setIsSaving(true);
        try {
            const res = await createJournalEntry(payload);
            showSuccess(res.message || "Journal entry created successfully.", 3000);
            setJournalForm(getDefaultJournalForm());
            setPostingRows([createEmptyRow(1), createEmptyRow(2)]);
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create journal entry"));
        } finally {
            setIsSaving(false);
        }
    };

    return (
        <div className="operations">
            <div className="transactions">
                <div className="journal">
                    <h2 className="journal_heading">Journal</h2>
                    <span className="journal_field">
                        <label htmlFor="journal-date" className="journal_label">
                            Date
                        </label>
                        <input
                            id="journal-date"
                            name="effective_date"
                            type="date"
                            className="journal_control"
                            value={journalForm.effective_date}
                            onChange={handleJournalChange}
                        />
                    </span>
                    <span className="journal_field">
                        <label htmlFor="journal-counter-party" className="journal_label">
                            Counter Party
                        </label>
                        <select
                            id="journal-counter-party"
                            name="counter_party_id"
                            className="journal_control"
                            value={journalForm.counter_party_id}
                            onChange={handleJournalChange}
                            disabled={isLoadingLookups}
                        >
                            <option value="">None / Optional</option>
                            {counterParties.map((cp) => (
                                <option key={cp.id} value={cp.id}>
                                    {cp.name}
                                </option>
                            ))}
                        </select>
                    </span>
                    <span className="journal_field">
                        <label htmlFor="journal-payment-method" className="journal_label">
                            Payment Method
                        </label>
                        <select
                            id="journal-payment-method"
                            name="payment_method"
                            className="journal_control"
                            value={journalForm.payment_method}
                            onChange={handleJournalChange}
                        >
                            <option value="">Select Method</option>
                            {Object.entries(PAYMENT_METHOD_OPTIONS).map(([value, label]) => (
                                <option key={value} value={value}>
                                    {label}
                                </option>
                            ))}
                        </select>
                    </span>
                    <span className="journal_field">
                        <label htmlFor="journal-application" className="journal_label">
                            Application
                        </label>
                        <select
                            id="journal-application"
                            name="application"
                            className="journal_control"
                            value={journalForm.application}
                            onChange={handleJournalChange}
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
                        <label htmlFor="journal-reference-id" className="journal_label">
                            Reference ID
                        </label>
                        <input
                            id="journal-reference-id"
                            name="reference_id"
                            type="text"
                            placeholder="Optional Ref #"
                            className="journal_control"
                            value={journalForm.reference_id}
                            onChange={handleJournalChange}
                        />
                    </span>
                    <span className="journal_field journal_field_wide">
                        <label htmlFor="journal-description" className="journal_label">
                            Description
                        </label>
                        <textarea
                            id="journal-description"
                            name="description"
                            placeholder="Notes or transaction description..."
                            className="journal_control journal_textarea"
                            value={journalForm.description}
                            onChange={handleJournalChange}
                        />
                    </span>
                </div>

                <div className="postings">
                    <h2 className="postings_heading">Postings</h2>
                    <div className="posting_content">
                        <div className="posting_table_section">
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

                            <div className="posting_table_wrapper">
                                <table className="posting_table">
                                    <thead className="posting_thead">
                                        <tr className="posting_tr">
                                            <th className="posting_th posting_th_check">
                                                <input
                                                    type="checkbox"
                                                    aria-label="Select all posting rows"
                                                    className="posting_checkbox"
                                                    checked={allChecked}
                                                    onChange={handleToggleAll}
                                                />
                                            </th>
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
                                                <td colSpan={4} className="posting_empty_cell">
                                                    No posting rows. Click "+ Add Row" to add an
                                                    entry.
                                                </td>
                                            </tr>
                                        ) : (
                                            postingRows.map((row) => (
                                                <tr key={row.rowId} className="posting_tr">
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
                                                            disabled={isLoadingLookups || isSaving}
                                                        >
                                                            <option value="">
                                                                {isLoadingLookups
                                                                    ? "Loading accounts..."
                                                                    : "Select Account"}
                                                            </option>
                                                            {ledgerAccounts.map((acc) => (
                                                                <option key={acc.id} value={acc.id}>
                                                                    {acc.name} ({acc.currency_code})
                                                                </option>
                                                            ))}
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
                                                            disabled={isSaving}
                                                        />
                                                    </td>
                                                </tr>
                                            ))
                                        )}
                                    </tbody>
                                </table>
                            </div>
                        </div>

                        <div className="posting_dashboard_wrapper">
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
            </div>
        </div>
    );
}

export default Operations;
