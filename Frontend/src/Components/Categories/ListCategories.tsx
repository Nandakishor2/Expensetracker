import Text from "../UI/Text"
import { FaEdit } from "react-icons/fa";
import { MdDeleteForever } from "react-icons/md";
import type { CategoryDetails } from "./Types";
import { formatToIST } from "../../Utils/dateUtils";

type CategoryListProps = {
    categoryList: CategoryDetails[]
    onEditCategory: (selectedCategory: CategoryDetails) => void
    onDeleteCategory: (categoryID: string) => void
}

function ListCategories({ categoryList, onEditCategory, onDeleteCategory }: CategoryListProps) {
    return (
        <div className="overflow-x-auto">
            <table className="w-full border-b border-white/10 pb-3">
                <thead className="px-4 py-3 whitespace-nowrap text-left">
                    <tr>
                        <th className="px-4 py-3 whitespace-nowrap text-left"><Text color="primary" size="label">Category ID</Text></th>
                        <th className="px-4 py-3 whitespace-nowrap text-left"><Text color="primary" size="label">Category Name</Text></th>
                        <th className="px-4 py-3 whitespace-nowrap text-left"><Text color="primary" size="label">Description</Text></th>
                        <th className="px-4 py-3 whitespace-nowrap text-left"><Text color="primary" size="label">Status</Text></th>
                        <th className="px-4 py-3 whitespace-nowrap text-left"><Text color="primary" size="label">Created Date</Text></th>
                        <th className="px-4 py-3 whitespace-nowrap text-left"><Text color="primary" size="label">Updated Date</Text></th>
                        <th className="px-4 py-3 whitespace-nowrap text-left"><Text color="primary" size="label">Actions</Text></th>
                    </tr>
                </thead>
                <tbody>
                    {
                        categoryList.length > 0 ? (
                            categoryList.map((row) => (
                                <tr key={row.categoryID} className="border-b border-white/5 hover:bg-white/5 transition-colors">
                                    <td className="px-4 py-3 whitespace-nowrap text-left">
                                        <Text color="primary" size="label">{row.categoryID}</Text>
                                    </td>
                                    <td className="px-4 py-3 whitespace-nowrap text-left">
                                        <Text color="primary" size="label">{row.categoryName}</Text>
                                    </td>
                                    <td className="px-4 py-3 text-left max-w-xs truncate">
                                        <Text color="primary" size="label">{row.description || "-"}</Text>
                                    </td>
                                    <td className="px-4 py-3 whitespace-nowrap text-left">
                                        <span className={`inline-flex items-center px-2 py-0.5 rounded text-xs font-medium ${
                                            row.activeStatus ? "bg-green-900/50 text-green-300" : "bg-red-900/50 text-red-300"
                                        }`}>
                                            {row.activeStatus ? "Active" : "Inactive"}
                                        </span>
                                    </td>
                                    <td className="px-4 py-3 whitespace-nowrap text-left">
                                        <Text color="primary" size="label">{formatToIST(row.createdDate)}</Text>
                                    </td>
                                    <td className="px-4 py-3 whitespace-nowrap text-left">
                                        <Text color="primary" size="label">{formatToIST(row.updatedDate)}</Text>
                                    </td>
                                    <td className="px-4 py-3 whitespace-nowrap text-left">
                                        <div className="flex gap-4 items-center">
                                            <button
                                                type="button"
                                                onClick={() => onEditCategory(row)}
                                                aria-label={`Edit ${row.categoryName}`}
                                                className="text-green-500 hover:text-green-400 cursor-pointer"
                                            >
                                                <FaEdit className="text-xl" />
                                            </button>

                                            <button
                                                type="button"
                                                onClick={() => onDeleteCategory(row.categoryID || "")}
                                                aria-label={`Delete ${row.categoryName}`}
                                                className="text-red-500 hover:text-red-400 cursor-pointer"
                                            >
                                                <MdDeleteForever className="text-xl" />
                                            </button>
                                        </div>
                                    </td>
                                </tr>
                            ))
                        ) : (
                            <tr className="text-center">
                                <td colSpan={7} className="pt-16 pb-16 text-center">
                                    <Text color="danger" size="heading">
                                        <h1>There are no categories to display</h1>
                                    </Text>
                                </td>
                            </tr>
                        )
                    }
                </tbody>
            </table>
        </div>
    )
}

export default ListCategories
