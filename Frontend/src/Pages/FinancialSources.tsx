import { useCallback, useEffect, useState } from "react";
import AddFinancialSource from "../Components/FinancialSources/AddFinancialSource";
import UpdateFinancialSource from "../Components/FinancialSources/UpdateFinancialSource";
import ListFinancialSources from "../Components/FinancialSources/ListFinancialSources";
import type { FinancialSourceDetails } from "../Components/FinancialSources/Types";
import { deleteFinancialSource, getFinancialSources } from "../API/financialSourceAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function FinancialSources() {
    const [financialSources, setFinancialSources] = useState<FinancialSourceDetails[]>([]);
    const [selectedFinancialSource, setSelectedFinancialSource] =
        useState<FinancialSourceDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();

    const refreshFinancialSourcesTable = useCallback(async () => {
        try {
            const responseData = await getFinancialSources({ page: 1, limit: 100 });
            setFinancialSources(responseData.financial_sources || []);
            setSelectedFinancialSource(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Financial Source details could not be fetched")
                );
            }
            setFinancialSources([]);
            setSelectedFinancialSource(null);
        }
    }, [showFailure]);

    const handleDeleteFinancialSource = useCallback(
        async (financialSourceId: string) => {
            try {
                const responseData = await deleteFinancialSource(financialSourceId);
                showSuccess(responseData.message || "Financial source is deleted", 3000);
                await refreshFinancialSourcesTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Financial source could not be deleted"));
            }
        },
        [refreshFinancialSourcesTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getFinancialSources({ page: 1, limit: 100 });
                if (active) {
                    setFinancialSources(responseData.financial_sources || []);
                    setSelectedFinancialSource(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Financial Source details could not be fetched")
                        );
                    }
                    setFinancialSources([]);
                    setSelectedFinancialSource(null);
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
                <h2 className="text-base/7 font-semibold text-white">Financial Sources</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your financial sources from here.
                </p>
            </div>
            {selectedFinancialSource != null ? (
                <UpdateFinancialSource
                    key={selectedFinancialSource.id}
                    existingDetails={selectedFinancialSource}
                    refreshTableFunction={refreshFinancialSourcesTable}
                />
            ) : (
                <AddFinancialSource refreshTableFunction={refreshFinancialSourcesTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListFinancialSources
                financialSources={financialSources}
                onEditFinancialSource={(selected) => setSelectedFinancialSource(selected)}
                onDeleteFinancialSource={handleDeleteFinancialSource}
            />
        </>
    );
}

export default FinancialSources;
