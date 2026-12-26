import { useCallback, useEffect, useState } from "react";
import AddCounterParty from "../Components/CounterParties/AddCounterParty";
import UpdateCounterParty from "../Components/CounterParties/UpdateCounterParty";
import ListCounterParties from "../Components/CounterParties/ListCounterParties";
import type { CounterPartyDetails } from "../Components/CounterParties/Types";
import { deleteCounterParty, getCounterParties } from "../API/counterPartyAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function CounterParties() {
    const [counterParties, setCounterParties] = useState<CounterPartyDetails[]>([]);
    const [selectedCounterParty, setSelectedCounterParty] =
        useState<CounterPartyDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();

    const refreshCounterPartiesTable = useCallback(async () => {
        try {
            const responseData = await getCounterParties({ page: 1, limit: 100 });
            setCounterParties(responseData.counter_parties || []);
            setSelectedCounterParty(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(
                    getErrorMessage(error, "Counter party details could not be fetched")
                );
            }
            setCounterParties([]);
            setSelectedCounterParty(null);
        }
    }, [showFailure]);

    const handleDeleteCounterParty = useCallback(
        async (counterPartyId: string) => {
            try {
                const responseData = await deleteCounterParty(counterPartyId);
                showSuccess(responseData.message || "Counter party is deleted", 3000);
                await refreshCounterPartiesTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Counter party could not be deleted"));
            }
        },
        [refreshCounterPartiesTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getCounterParties({ page: 1, limit: 100 });
                if (active) {
                    setCounterParties(responseData.counter_parties || []);
                    setSelectedCounterParty(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(
                            getErrorMessage(error, "Counter party details could not be fetched")
                        );
                    }
                    setCounterParties([]);
                    setSelectedCounterParty(null);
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
                <h2 className="text-base/7 font-semibold text-white">Counter Parties</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your counter parties from here.
                </p>
            </div>
            {selectedCounterParty != null ? (
                <UpdateCounterParty
                    key={selectedCounterParty.id}
                    existingDetails={selectedCounterParty}
                    refreshTableFunction={refreshCounterPartiesTable}
                />
            ) : (
                <AddCounterParty refreshTableFunction={refreshCounterPartiesTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListCounterParties
                counterParties={counterParties}
                onEditCounterParty={(selected) => setSelectedCounterParty(selected)}
                onDeleteCounterParty={handleDeleteCounterParty}
            />
        </>
    );
}

export default CounterParties;
