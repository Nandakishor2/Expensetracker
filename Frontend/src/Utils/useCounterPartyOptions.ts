import { useCallback, useEffect, useState } from "react";
import { getCounterParties } from "../API/counterPartyAPI";
import type { CounterPartyDetails } from "../Components/CounterParties/Types";
import { isNotFoundError } from "./errorUtils";

export function useCounterPartyOptions() {
    const [counterParties, setCounterParties] = useState<CounterPartyDetails[]>([]);

    const refreshCounterParties = useCallback(async () => {
        try {
            const data = await getCounterParties({ page: 1, limit: 100 });
            setCounterParties(data.counter_parties || []);
        } catch (err: unknown) {
            if (!isNotFoundError(err)) {
                console.error("Failed to fetch counter parties", err);
            }
            setCounterParties([]);
        }
    }, []);

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const data = await getCounterParties({ page: 1, limit: 100 });
                if (active) {
                    setCounterParties(data.counter_parties || []);
                }
            } catch (err: unknown) {
                if (!isNotFoundError(err)) {
                    console.error("Failed to fetch counter parties", err);
                }
                if (active) {
                    setCounterParties([]);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, []);

    const counterPartiesMap: Record<string, string> = {};
    const counterPartyOptions: Record<string, string> = { "": "None / Optional" };

    counterParties.forEach((cp) => {
        const label = cp.contact_type
            ? `${cp.normalized_name} (${cp.contact_type})`
            : cp.normalized_name;
        counterPartiesMap[cp.id] = label;
        counterPartyOptions[cp.id] = label;
    });

    return {
        counterParties,
        counterPartiesMap,
        counterPartyOptions,
        refreshCounterParties,
    };
}
