import { FaEdit } from "react-icons/fa";
import { MdDeleteForever } from "react-icons/md";
import Text from "../UI/Text";
import type { TransactionDetails } from "./Types";
import { formatToIST } from "../../Utils/dateUtils";

type ListTransactionsProps = {
    transactions: TransactionDetails[];
    financialSourcesMap?: Record<string, string>;
    applicationsMap?: Record<string, string>;
    expendituresMap?: Record<string, string>;
    onEditTransaction: (selected: TransactionDetails) => void;
    onDeleteTransaction: (transactionId: string) => void;
};

function ListTransactions({
    transactions,
    financialSourcesMap = {},
    applicationsMap = {},
    expendituresMap = {},
    onEditTransaction,
    onDeleteTransaction,
}: ListTransactionsProps) {
    return (
        <table className="w-full border-b border-white/10 pb-3">
            <thead className="px-4 py-3 whitespace-nowrap text-left">
                <tr>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Transaction Type</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Status</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Amount</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Financial Source</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Application</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Expenditure</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Note</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Created At</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Actions</Text>
                    </th>
                </tr>
            </thead>
            <tbody>
                {transactions.length > 0 ? (
                    transactions.map((row) => (
                        <tr key={row.id}>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.transaction_type}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.transaction_status}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.transaction_amount}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {financialSourcesMap[row.financial_source_id] || row.financial_source_id}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {applicationsMap[row.application_id] || row.application_id}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {expendituresMap[row.expenditure_id] || row.expenditure_id}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.transaction_note}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{formatToIST(row.created_at)}</Text>
                            </td>
                            <td className="flex gap-4 pt-4 pb-4 px-4">
                                <button
                                    type="button"
                                    onClick={() => onEditTransaction(row)}
                                    aria-label={`Edit ${row.transaction_type}`}
                                    className="text-green-500 hover:text-green-400 cursor-pointer"
                                >
                                    <FaEdit className="text-xl" />
                                </button>
                                <button
                                    type="button"
                                    onClick={() => onDeleteTransaction(row.id)}
                                    aria-label={`Delete ${row.transaction_type}`}
                                    className="text-red-500 hover:text-red-400 cursor-pointer"
                                >
                                    <MdDeleteForever className="text-xl" />
                                </button>
                            </td>
                        </tr>
                    ))
                ) : (
                    <tr className="text-center">
                        <td colSpan={9} className="pt-16 pb-16 text-center">
                            <Text color="danger" size="heading">
                                <h1>There are no transactions to display</h1>
                            </Text>
                        </td>
                    </tr>
                )}
            </tbody>
        </table>
    );
}

export default ListTransactions;
