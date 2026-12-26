import { FaEdit } from "react-icons/fa";
import { MdDeleteForever } from "react-icons/md";
import Text from "../UI/Text";
import type { PostingDetails } from "./Types";
import { formatToIST } from "../../Utils/dateUtils";

type ListPostingsProps = {
    postings: PostingDetails[];
    journalEntriesMap?: Record<string, string>;
    ledgerAccountsMap?: Record<string, string>;
    onEditPosting: (selected: PostingDetails) => void;
    onDeletePosting: (postingId: string) => void;
};

function ListPostings({
    postings,
    journalEntriesMap = {},
    ledgerAccountsMap = {},
    onEditPosting,
    onDeletePosting,
}: ListPostingsProps) {
    return (
        <table className="w-full border-b border-white/10 pb-3">
            <thead className="px-4 py-3 whitespace-nowrap text-left">
                <tr>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Journal Entry</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Ledger Account</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Amount (Paisa)</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Application Used</Text>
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
                {postings.length > 0 ? (
                    postings.map((row) => (
                        <tr key={row.id}>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {journalEntriesMap[row.journal_entry_id] || row.journal_entry_id}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {ledgerAccountsMap[row.ledger_account_id] || row.ledger_account_id}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.amount_minor}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.application_used}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{formatToIST(row.created_at)}</Text>
                            </td>
                            <td className="flex gap-4 pt-4 pb-4 px-4">
                                <button
                                    type="button"
                                    onClick={() => onEditPosting(row)}
                                    aria-label={`Edit ${row.application_used}`}
                                    className="text-green-500 hover:text-green-400 cursor-pointer"
                                >
                                    <FaEdit className="text-xl" />
                                </button>
                                <button
                                    type="button"
                                    onClick={() => onDeletePosting(row.id)}
                                    aria-label={`Delete ${row.application_used}`}
                                    className="text-red-500 hover:text-red-400 cursor-pointer"
                                >
                                    <MdDeleteForever className="text-xl" />
                                </button>
                            </td>
                        </tr>
                    ))
                ) : (
                    <tr className="text-center">
                        <td colSpan={6} className="pt-16 pb-16 text-center">
                            <Text color="danger" size="heading">
                                <h1>There are no postings to display</h1>
                            </Text>
                        </td>
                    </tr>
                )}
            </tbody>
        </table>
    );
}

export default ListPostings;
