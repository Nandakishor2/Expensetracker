import { useState, type ChangeEvent } from "react";
import Button from "../UI/Button";
import Text from "../UI/Text";
import type { CreateTransaction } from "./Types";
import TransactionFormFields from "./TransactionFormFields";
import { createMultipleTransactions } from "../../API/transactionAPI";
import { useAPIResponse } from "../../Context/APIResponse";
import { getErrorMessage } from "../../Utils/errorUtils";

type AddMultipleTransactionsProps = {
    financialSourceOptions: Record<string, string>;
    applicationOptions: Record<string, string>;
    expenditureOptions: Record<string, string>;
    refreshTableFunction: () => Promise<void>;
};

type TransactionRow = {
    rowKey: number;
    data: CreateTransaction;
};

function createEmptyRow(rowKey: number): TransactionRow {
    return {
        rowKey,
        data: {
            transaction_type: "EXPENSE",
            transaction_status: "PENDING",
            transaction_amount: 0,
            financial_source_id: "",
            application_id: "",
            expenditure_id: "",
            transaction_note: "",
        },
    };
}

function AddMultipleTransactions({
    financialSourceOptions,
    applicationOptions,
    expenditureOptions,
    refreshTableFunction,
}: AddMultipleTransactionsProps) {
    const [nextKey, setNextKey] = useState(2);
    const [rows, setRows] = useState<TransactionRow[]>(() => [createEmptyRow(1)]);
    const [isSubmitting, setIsSubmitting] = useState(false);
    const { showSuccess, showFailure } = useAPIResponse();

    const handleRowChange = (
        rowKey: number,
        e: ChangeEvent<HTMLInputElement | HTMLSelectElement>
    ) => {
        const { name, value } = e.target;
        setRows((prev) =>
            prev.map((row) =>
                row.rowKey === rowKey
                    ? { ...row, data: { ...row.data, [name]: value } }
                    : row
            )
        );
    };

    const handleAddRow = () => {
        const key = nextKey;
        setNextKey((k) => k + 1);
        setRows((prev) => [...prev, createEmptyRow(key)]);
    };

    const handleRemoveRow = (rowKey: number) => {
        setRows((prev) => (prev.length > 1 ? prev.filter((row) => row.rowKey !== rowKey) : prev));
    };

    const handleClear = () => {
        const key = nextKey;
        setNextKey((k) => k + 1);
        setRows([createEmptyRow(key)]);
    };

    const handleCreateMultiple = async () => {
        setIsSubmitting(true);
        try {
            const transaction_list: CreateTransaction[] = rows.map((row) => ({
                ...row.data,
                transaction_amount: Number(row.data.transaction_amount),
            }));
            const res = await createMultipleTransactions({ transaction_list });
            showSuccess(res.message || "Transactions created successfully.", 3000);
            handleClear();
            await refreshTableFunction();
        } catch (error: unknown) {
            showFailure(getErrorMessage(error, "Failed to create transactions"));
        } finally {
            setIsSubmitting(false);
        }
    };

    return (
        <div className="mt-5 space-y-4">
            {rows.map((row, index) => (
                <div
                    key={row.rowKey}
                    className="bg-white/5 p-4 rounded-lg border border-white/10"
                >
                    <div className="flex items-center justify-between mb-3">
                        <Text color="primary" size="label">
                            Transaction #{index + 1}
                        </Text>
                        {rows.length > 1 && (
                            <Button
                                type="button"
                                variant="danger"
                                onClick={() => handleRemoveRow(row.rowKey)}
                                className="text-xs px-3 py-1"
                                disabled={isSubmitting}
                            >
                                Remove
                            </Button>
                        )}
                    </div>
                    <div className="grid sm:grid-cols-12 gap-2">
                        <TransactionFormFields
                            transactionDetails={row.data}
                            financialSourceOptions={financialSourceOptions}
                            applicationOptions={applicationOptions}
                            expenditureOptions={expenditureOptions}
                            idSuffix={`_${row.rowKey}`}
                            onChange={(e) => handleRowChange(row.rowKey, e)}
                        />
                    </div>
                </div>
            ))}

            <div className="flex flex-wrap items-center justify-between gap-2">
                <Button
                    type="button"
                    variant="secondary"
                    onClick={handleAddRow}
                    className="text-sm"
                    disabled={isSubmitting}
                >
                    + Add Row
                </Button>
                <div className="flex gap-2">
                    <Button
                        type="button"
                        variant="ghost"
                        onClick={handleClear}
                        className="text-sm"
                        disabled={isSubmitting}
                    >
                        Clear
                    </Button>
                    <Button
                        type="button"
                        variant="primary"
                        onClick={handleCreateMultiple}
                        className="text-sm"
                        disabled={isSubmitting}
                    >
                        {isSubmitting ? "Adding..." : `Add All (${rows.length})`}
                    </Button>
                </div>
            </div>
        </div>
    );
}

export default AddMultipleTransactions;
