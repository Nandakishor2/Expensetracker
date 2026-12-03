import { useCallback, useEffect, useState } from "react";
import AddInvestment from "../Components/Investments/AddInvestment";
import UpdateInvestment from "../Components/Investments/UpdateInvestment";
import ListInvestments from "../Components/Investments/ListInvestments";
import type { InvestmentDetails } from "../Components/Investments/Types";
import { deleteInvestment, getInvestments } from "../API/investmentAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useFinancialSourceOptions } from "../Utils/useFinancialSourceOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function Investments() {
    const [investments, setInvestments] = useState<InvestmentDetails[]>([]);
    const [selectedInvestment, setSelectedInvestment] =
        useState<InvestmentDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();
    const { financialSourcesMap, refreshFinancialSources } = useFinancialSourceOptions();

    const refreshInvestmentsTable = useCallback(async () => {
        try {
            await refreshFinancialSources();
            const responseData = await getInvestments({ page: 1, limit: 100 });
            setInvestments(responseData.investments || []);
            setSelectedInvestment(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(getErrorMessage(error, "Investment details could not be fetched"));
            }
            setInvestments([]);
            setSelectedInvestment(null);
        }
    }, [refreshFinancialSources, showFailure]);

    const handleDeleteInvestment = useCallback(
        async (investmentId: string) => {
            try {
                const responseData = await deleteInvestment(investmentId);
                showSuccess(responseData.message || "Investment is deleted", 3000);
                await refreshInvestmentsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Investment could not be deleted"));
            }
        },
        [refreshInvestmentsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getInvestments({ page: 1, limit: 100 });
                if (active) {
                    setInvestments(responseData.investments || []);
                    setSelectedInvestment(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Investment details could not be fetched")
                        );
                    }
                    setInvestments([]);
                    setSelectedInvestment(null);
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
                <h2 className="text-base/7 font-semibold text-white">Investments</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your investments from here.
                </p>
            </div>
            {selectedInvestment != null ? (
                <UpdateInvestment
                    key={selectedInvestment.id}
                    existingDetails={selectedInvestment}
                    refreshTableFunction={refreshInvestmentsTable}
                />
            ) : (
                <AddInvestment refreshTableFunction={refreshInvestmentsTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListInvestments
                investments={investments}
                financialSourcesMap={financialSourcesMap}
                onEditInvestment={(selected) => setSelectedInvestment(selected)}
                onDeleteInvestment={handleDeleteInvestment}
            />
        </>
    );
}

export default Investments;
