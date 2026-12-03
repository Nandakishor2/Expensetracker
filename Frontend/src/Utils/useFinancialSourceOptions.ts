import { useCallback, useEffect, useState } from "react";
import { getFinancialSources } from "../API/financialSourceAPI";
import type { FinancialSourceDetails } from "../Components/FinancialSources/Types";
import { isNotFoundError } from "./errorUtils";

export function useFinancialSourceOptions() {
    const [financialSources, setFinancialSources] = useState<FinancialSourceDetails[]>([]);

    const refreshFinancialSources = useCallback(async () => {
        try {
            const data = await getFinancialSources({ page: 1, limit: 100 });
            setFinancialSources(data.financial_sources || []);
        } catch (err: unknown) {
            if (!isNotFoundError(err)) {
                console.error("Failed to fetch financial sources", err);
            }
            setFinancialSources([]);
        }
    }, []);

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const data = await getFinancialSources({ page: 1, limit: 100 });
                if (active) {
                    setFinancialSources(data.financial_sources || []);
                }
            } catch (err: unknown) {
                if (!isNotFoundError(err)) {
                    console.error("Failed to fetch financial sources", err);
                }
                if (active) {
                    setFinancialSources([]);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, []);

    const financialSourcesMap: Record<string, string> = {};
    const financialSourceOptions: Record<string, string> = { "": "Select Financial Source" };

    financialSources.forEach((fs) => {
        const label = `${fs.source_type} - ${fs.source_description}`;
        financialSourcesMap[fs.id] = label;
        financialSourceOptions[fs.id] = label;
    });

    return {
        financialSources,
        financialSourcesMap,
        financialSourceOptions,
        refreshFinancialSources,
    };
}
