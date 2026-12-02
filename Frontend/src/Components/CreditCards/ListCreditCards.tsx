import { FaEdit } from "react-icons/fa";
import { MdDeleteForever } from "react-icons/md";
import Text from "../UI/Text";
import type { CreditCardDetails } from "./Types";

type ListCreditCardsProps = {
    creditCards: CreditCardDetails[];
    financialSourcesMap?: Record<string, string>;
    onEditCreditCard: (selected: CreditCardDetails) => void;
    onDeleteCreditCard: (creditCardId: string) => void;
};

function ListCreditCards({
    creditCards,
    financialSourcesMap = {},
    onEditCreditCard,
    onDeleteCreditCard,
}: ListCreditCardsProps) {
    return (
        <table className="w-full border-b border-white/10 pb-3">
            <thead className="px-4 py-3 whitespace-nowrap text-left">
                <tr>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Bank Name</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Card Number</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Credit Limit</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Financial Source</Text>
                    </th>
                    <th className="px-4 py-3 whitespace-nowrap text-left">
                        <Text color="primary" size="label">Actions</Text>
                    </th>
                </tr>
            </thead>
            <tbody>
                {creditCards.length > 0 ? (
                    creditCards.map((row) => (
                        <tr key={row.id}>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.bankName}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.card_number}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">{row.credit_limit}</Text>
                            </td>
                            <td className="px-4 py-3 whitespace-nowrap text-left">
                                <Text color="primary" size="label">
                                    {financialSourcesMap[row.financial_source_id] || row.financial_source_id}
                                </Text>
                            </td>
                            <td className="flex gap-4 pt-4 pb-4 px-4">
                                <button
                                    type="button"
                                    onClick={() => onEditCreditCard(row)}
                                    aria-label={`Edit ${row.bankName}`}
                                    className="text-green-500 hover:text-green-400 cursor-pointer"
                                >
                                    <FaEdit className="text-xl" />
                                </button>
                                <button
                                    type="button"
                                    onClick={() => onDeleteCreditCard(row.id)}
                                    aria-label={`Delete ${row.bankName}`}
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
                                <h1>There are no credit cards to display</h1>
                            </Text>
                        </td>
                    </tr>
                )}
            </tbody>
        </table>
    );
}

export default ListCreditCards;
