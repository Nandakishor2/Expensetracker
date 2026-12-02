import { FaEdit } from "react-icons/fa";
import { MdDeleteForever } from "react-icons/md";
import Text from "../UI/Text";
import type { FinancialSourceDetails } from "./Types";
import { formatToIST } from "../../Utils/dateUtils";

type ListFinancialSourcesProps = {
    financialSources: FinancialSourceDetails[];
    onEditFinancialSource: (selected: FinancialSourceDetails) => void;
    onDeleteFinancialSource: (financialSourceId: string) => void;
};

function ListFinancialSources({
    financialSources,
    onEditFinancialSource,
    onDeleteFinancialSource,
}: ListFinancialSourcesProps) {
    return (
        <table className="w-full border-b border-white/10 pb-3">
            <thead className="px-4 py-3 whitespace-nowrap text-left">
                <tr>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Source Type</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Description</Text>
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
                {financialSources.length > 0 ? (
                    financialSources.map((row) => (
                        <tr key={row.id}>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.source_type}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.source_description}</Text>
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
                                    onClick={() => onEditFinancialSource(row)}
                                    aria-label={`Edit ${row.source_description}`}
                                    className="text-green-500 hover:text-green-400 cursor-pointer"
                                >
                                    <FaEdit className="text-xl" />
                                </button>
                                <button
                                    type="button"
                                    onClick={() => onDeleteFinancialSource(row.id)}
                                    aria-label={`Delete ${row.source_description}`}
                                    className="text-red-500 hover:text-red-400 cursor-pointer"
                                >
                                    <MdDeleteForever className="text-xl" />
                                </button>
                            </td>
                        </tr>
                    ))
                ) : (
                    <tr className="text-center">
                        <td colSpan={5} className="pt-16 pb-16 text-center">
                            <Text color="danger" size="heading">
                                <h1>There are no financial sources to display</h1>
                            </Text>
                        </td>
                    </tr>
                )}
            </tbody>
        </table>
    );
}

export default ListFinancialSources;
