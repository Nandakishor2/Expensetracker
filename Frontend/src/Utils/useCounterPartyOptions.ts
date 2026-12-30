import { useCallback, useEffect, useState } from "react";
import { getCounterPartyDropdown } from "../API/counterPartyAPI";
import type { CounterPartyDropdownItem } from "../Components/CounterParties/Types";
import { isNotFoundError } from "./errorUtils";

export function useCounterPartyOptions() {
    const [counterParties, setCounterParties] = useState<CounterPartyDropdownItem[]>([]);

    const refreshCounterParties = useCallback(async () => {
        try {
            const data = await getCounterPartyDropdown();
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
                const data = await getCounterPartyDropdown();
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
        counterPartiesMap[cp.id] = cp.name;
        counterPartyOptions[cp.id] = cp.name;
    });

    return {
        counterParties,
        counterPartiesMap,
        counterPartyOptions,
        refreshCounterParties,
    };
}
