import { useCallback, useEffect, useState } from "react";
import AddReceivable from "../Components/Receivables/AddReceivable";
import UpdateReceivable from "../Components/Receivables/UpdateReceivable";
import ListReceivables from "../Components/Receivables/ListReceivables";
import type { ReceivableDetails } from "../Components/Receivables/Types";
import { deleteReceivable, getReceivables } from "../API/receivableAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { useExpenditureOptions } from "../Utils/useExpenditureOptions";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function Receivables() {
    const [receivables, setReceivables] = useState<ReceivableDetails[]>([]);
    const [selectedReceivable, setSelectedReceivable] =
        useState<ReceivableDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();
    const { expendituresMap, expenditureOptions, refreshExpenditures } =
        useExpenditureOptions();

    const refreshReceivablesTable = useCallback(async () => {
        try {
            await refreshExpenditures();
            const responseData = await getReceivables({ page: 1, limit: 100 });
            setReceivables(responseData.receivables || []);
            setSelectedReceivable(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Receivable details could not be fetched")
                );
            }
            setReceivables([]);
            setSelectedReceivable(null);
        }
    }, [refreshExpenditures, showFailure]);

    const handleDeleteReceivable = useCallback(
        async (receivableId: string) => {
            try {
                const responseData = await deleteReceivable(receivableId);
                showSuccess(responseData.message || "Receivable is deleted", 3000);
                await refreshReceivablesTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Receivable could not be deleted"));
            }
        },
        [refreshReceivablesTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getReceivables({ page: 1, limit: 100 });
                if (active) {
                    setReceivables(responseData.receivables || []);
                    setSelectedReceivable(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Receivable details could not be fetched")
                        );
                    }
                    setReceivables([]);
                    setSelectedReceivable(null);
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
                <h2 className="text-base/7 font-semibold text-white">Receivables</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your receivables from here.
                </p>
            </div>
            {selectedReceivable != null ? (
                <UpdateReceivable
                    key={selectedReceivable.id}
                    existingDetails={selectedReceivable}
                    expenditureOptions={expenditureOptions}
                    refreshTableFunction={refreshReceivablesTable}
                />
            ) : (
                <AddReceivable
                    expenditureOptions={expenditureOptions}
                    refreshTableFunction={refreshReceivablesTable}
                />
            )}

            <hr className="mt-4 mb-2" />
            <ListReceivables
                receivables={receivables}
                expendituresMap={expendituresMap}
                onEditReceivable={(selected) => setSelectedReceivable(selected)}
                onDeleteReceivable={handleDeleteReceivable}
            />
        </>
    );
}

export default Receivables;
