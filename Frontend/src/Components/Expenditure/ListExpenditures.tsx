import { FaEdit } from "react-icons/fa";
import { MdDeleteForever } from "react-icons/md";
import Text from "../UI/Text";
import type { ExpenditureDetails } from "./Types";
import { formatToIST } from "../../Utils/dateUtils";

type ListExpendituresProps = {
    expenditures: ExpenditureDetails[];
    onEditExpenditure: (selected: ExpenditureDetails) => void;
    onDeleteExpenditure: (expenditureId: string) => void;
};

function ListExpenditures({
    expenditures,
    onEditExpenditure,
    onDeleteExpenditure,
}: ListExpendituresProps) {
    return (
        <table className="w-full border-b border-white/10 pb-3">
            <thead className="px-4 py-3 whitespace-nowrap text-left">
                <tr>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Category</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Description</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Recurring</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Status</Text>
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
                {expenditures.length > 0 ? (
                    expenditures.map((row) => (
                        <tr key={row.id}>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.expenditure_category}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.expenditure_description}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {row.is_recurring ? "Recurring" : "One-Time"}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color={row.is_active ? "primary" : "danger"} size="label">
                                    {row.is_active ? "Active" : "Inactive"}
                                </Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{formatToIST(row.created_at)}</Text>
                            </td>
                            <td className="flex gap-4 pt-4 pb-4 px-4">
                                <button
                                    type="button"
                                    onClick={() => onEditExpenditure(row)}
                                    aria-label={`Edit ${row.expenditure_description}`}
                                    className="text-green-500 hover:text-green-400 cursor-pointer"
                                >
                                    <FaEdit className="text-xl" />
                                </button>
                                <button
                                    type="button"
                                    onClick={() => onDeleteExpenditure(row.id)}
                                    aria-label={`Delete ${row.expenditure_description}`}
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
                                <h1>There are no expenditures to display</h1>
                            </Text>
                        </td>
                    </tr>
                )}
            </tbody>
        </table>
    );
}

export default ListExpenditures;
