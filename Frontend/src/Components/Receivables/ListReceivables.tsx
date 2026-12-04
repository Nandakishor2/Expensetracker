import { FaEdit } from "react-icons/fa";
import { MdDeleteForever } from "react-icons/md";
import Text from "../UI/Text";
import type { ReceivableDetails } from "./Types";
import { formatToISTDateOnly } from "../../Utils/dateUtils";

type ListReceivablesProps = {
    receivables: ReceivableDetails[];
    expendituresMap?: Record<string, string>;
    onEditReceivable: (selected: ReceivableDetails) => void;
    onDeleteReceivable: (receivableId: string) => void;
};

function ListReceivables({
    receivables,
    expendituresMap = {},
    onEditReceivable,
    onDeleteReceivable,
}: ListReceivablesProps) {
    return (
        <table className="w-full border-b border-white/10 pb-3">
            <thead className="px-4 py-3 whitespace-nowrap text-left">
                <tr>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Person Name</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Principle Amount</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Remaining Amount</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Due Date</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Status</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Expenditure</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Actions</Text>
                    </th>
                </tr>
            </thead>
            <tbody>
                {receivables.length > 0 ? (
                    receivables.map((row) => (
                        <tr key={row.id}>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.person_name}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.principle_amount}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.remaining_amount}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {formatToISTDateOnly(row.due_date)}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.recievable_status}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {expendituresMap[row.expenditure_id] || row.expenditure_id}
                                </Text>
                            </td>
                            <td className="flex gap-4 pt-4 pb-4 px-4">
                                <button
                                    type="button"
                                    onClick={() => onEditReceivable(row)}
                                    aria-label={`Edit ${row.person_name}`}
                                    className="text-green-500 hover:text-green-400 cursor-pointer"
                                >
                                    <FaEdit className="text-xl" />
                                </button>
                                <button
                                    type="button"
                                    onClick={() => onDeleteReceivable(row.id)}
                                    aria-label={`Delete ${row.person_name}`}
                                    className="text-red-500 hover:text-red-400 cursor-pointer"
                                >
                                    <MdDeleteForever className="text-xl" />
                                </button>
                            </td>
                        </tr>
                    ))
                ) : (
                    <tr className="text-center">
                        <td colSpan={7} className="pt-16 pb-16 text-center">
                            <Text color="danger" size="heading">
                                <h1>There are no receivables to display</h1>
                            </Text>
                        </td>
                    </tr>
                )}
            </tbody>
        </table>
    );
}

export default ListReceivables;
