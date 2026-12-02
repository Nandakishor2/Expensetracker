import { useCallback, useEffect, useState } from "react";
import AddCreditCard from "../Components/CreditCards/AddCreditCard";
import UpdateCreditCard from "../Components/CreditCards/UpdateCreditCard";
import ListCreditCards from "../Components/CreditCards/ListCreditCards";
import type { CreditCardDetails } from "../Components/CreditCards/Types";
import { deleteCreditCard, getCreditCards } from "../API/creditCardAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useFinancialSourceOptions } from "../Utils/useFinancialSourceOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function CreditCards() {
    const [creditCards, setCreditCards] = useState<CreditCardDetails[]>([]);
    const [selectedCreditCard, setSelectedCreditCard] = useState<CreditCardDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();
    const { financialSourcesMap, refreshFinancialSources } = useFinancialSourceOptions();

    const refreshCreditCardsTable = useCallback(async () => {
        try {
            await refreshFinancialSources();
            const responseData = await getCreditCards({ page: 1, limit: 100 });
            setCreditCards(responseData.credit_cards || []);
            setSelectedCreditCard(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(getErrorMessage(error, "Credit card details could not be fetched"));
            }
            setCreditCards([]);
            setSelectedCreditCard(null);
        }
    }, [refreshFinancialSources, showFailure]);

    const handleDeleteCreditCard = useCallback(
        async (creditCardId: string) => {
            try {
                const responseData = await deleteCreditCard(creditCardId);
                showSuccess(responseData.message || "Credit card is deleted", 3000);
                await refreshCreditCardsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Credit card could not be deleted"));
            }
        },
        [refreshCreditCardsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getCreditCards({ page: 1, limit: 100 });
                if (active) {
                    setCreditCards(responseData.credit_cards || []);
                    setSelectedCreditCard(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Credit card details could not be fetched")
                        );
                    }
                    setCreditCards([]);
                    setSelectedCreditCard(null);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, [showFailure]);

    return (
        <>
            <div className="border-b border-white/10 pb-3 ">
                <h2 className="text-base/7 font-semibold text-white">Credit Cards</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your credit cards from here.
                </p>
            </div>
            {selectedCreditCard != null ? (
                <UpdateCreditCard
                    key={selectedCreditCard.id}
                    existingDetails={selectedCreditCard}
                    refreshTableFunction={refreshCreditCardsTable}
                />
            ) : (
                <AddCreditCard refreshTableFunction={refreshCreditCardsTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListCreditCards
                creditCards={creditCards}
                financialSourcesMap={financialSourcesMap}
                onEditCreditCard={(selected) => setSelectedCreditCard(selected)}
                onDeleteCreditCard={handleDeleteCreditCard}
            />
        </>
    );
}

export default CreditCards;
