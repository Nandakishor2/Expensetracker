import { useCallback, useEffect, useState } from "react";
import { getApplications } from "../API/applicationAPI";
import type { TransactionApplicationDetails } from "../Components/Applications/Types";
import { isNotFoundError } from "./errorUtils";

export function useApplicationOptions() {
    const [applications, setApplications] = useState<TransactionApplicationDetails[]>([]);

    const refreshApplications = useCallback(async () => {
        try {
            const data = await getApplications({ page: 1, limit: 100 });
            setApplications(data.transaction_applications || []);
        } catch (err: unknown) {
            if (!isNotFoundError(err)) {
                console.error("Failed to fetch applications", err);
            }
            setApplications([]);
        }
    }, []);

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const data = await getApplications({ page: 1, limit: 100 });
                if (active) {
                    setApplications(data.transaction_applications || []);
                }
            } catch (err: unknown) {
                if (!isNotFoundError(err)) {
                    console.error("Failed to fetch applications", err);
                }
                if (active) {
                    setApplications([]);
                }
            }
        }
        void load();
        return () => {
            active = false;
        };
    }, []);

    const applicationsMap: Record<string, string> = {};
    const applicationOptions: Record<string, string> = { "": "Select Application" };

    applications.forEach((app) => {
        const label = app.app_name || app.id;
        applicationsMap[app.id] = label;
        applicationOptions[app.id] = label;
    });

    return {
        applications,
        applicationsMap,
        applicationOptions,
        refreshApplications,
    };
}
