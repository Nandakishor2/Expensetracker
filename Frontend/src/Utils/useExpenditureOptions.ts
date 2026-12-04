import { useCallback, useEffect, useState } from "react";
import { getExpenditures } from "../API/expenditureAPI";
import type { ExpenditureDetails } from "../Components/Expenditure/Types";
import { isNotFoundError } from "./errorUtils";

export function useExpenditureOptions() {
    const [expenditures, setExpenditures] = useState<ExpenditureDetails[]>([]);

    const refreshExpenditures = useCallback(async () => {
        try {
            const data = await getExpenditures({ page: 1, limit: 100 });
            setExpenditures(data.expenditures || []);
        } catch (err: unknown) {
            if (!isNotFoundError(err)) {
                console.error("Failed to fetch expenditures", err);
            }
            setExpenditures([]);
        }
    }, []);

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const data = await getExpenditures({ page: 1, limit: 100 });
                if (active) {
                    setExpenditures(data.expenditures || []);
                }
            } catch (err: unknown) {
                if (!isNotFoundError(err)) {
                    console.error("Failed to fetch expenditures", err);
                }
                if (active) {
                    setExpenditures([]);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, []);

    const expendituresMap: Record<string, string> = {};
    const expenditureOptions: Record<string, string> = { "": "Select Expenditure" };

    expenditures.forEach((exp) => {
        const label = `${exp.expenditure_description} (${exp.expenditure_category})`;
        expendituresMap[exp.id] = label;
        expenditureOptions[exp.id] = label;
    });

    return {
        expenditures,
        expendituresMap,
        expenditureOptions,
        refreshExpenditures,
    };
}
