import { useCallback, useEffect, useState } from "react";
import AddExpenditure from "../Components/Expenditure/AddExpenditure";
import UpdateExpenditureComponent from "../Components/Expenditure/UpdateExpenditure";
import ListExpenditures from "../Components/Expenditure/ListExpenditures";
import type { ExpenditureDetails } from "../Components/Expenditure/Types";
import { deleteExpenditure, getExpenditures } from "../API/expenditureAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function Expenditure() {
    const [expenditures, setExpenditures] = useState<ExpenditureDetails[]>([]);
    const [selectedExpenditure, setSelectedExpenditure] =
        useState<ExpenditureDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();

    const refreshExpendituresTable = useCallback(async () => {
        try {
            const responseData = await getExpenditures({ page: 1, limit: 100 });
            setExpenditures(responseData.expenditures || []);
            setSelectedExpenditure(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Expenditure details could not be fetched")
                );
            }
            setExpenditures([]);
            setSelectedExpenditure(null);
        }
    }, [showFailure]);

    const handleDeleteExpenditure = useCallback(
        async (expenditureId: string) => {
            try {
                const responseData = await deleteExpenditure(expenditureId);
                showSuccess(responseData.message || "Expenditure is deleted", 3000);
                await refreshExpendituresTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Expenditure could not be deleted"));
            }
        },
        [refreshExpendituresTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getExpenditures({ page: 1, limit: 100 });
                if (active) {
                    setExpenditures(responseData.expenditures || []);
                    setSelectedExpenditure(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Expenditure details could not be fetched")
                        );
                    }
                    setExpenditures([]);
                    setSelectedExpenditure(null);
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
                <h2 className="text-base/7 font-semibold text-white">Expenditure</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your expenditure targets from here.
                </p>
            </div>
            {selectedExpenditure != null ? (
                <UpdateExpenditureComponent
                    key={selectedExpenditure.id}
                    existingDetails={selectedExpenditure}
                    refreshTableFunction={refreshExpendituresTable}
                />
            ) : (
                <AddExpenditure refreshTableFunction={refreshExpendituresTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListExpenditures
                expenditures={expenditures}
                onEditExpenditure={(selected) => setSelectedExpenditure(selected)}
                onDeleteExpenditure={handleDeleteExpenditure}
            />
        </>
    );
}

export default Expenditure;
