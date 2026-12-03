import { useCallback, useEffect, useState } from "react";
import AddApplication from "../Components/Applications/AddApplication";
import UpdateApplication from "../Components/Applications/UpdateApplication";
import ListApplications from "../Components/Applications/ListApplications";
import type { TransactionApplicationDetails } from "../Components/Applications/Types";
import { deleteApplication, getApplications } from "../API/applicationAPI";
import { useAPIResponse } from "../Context/APIResponse";
import { getErrorMessage, isNotFoundError } from "../Utils/errorUtils";

function Applications() {
    const [applications, setApplications] = useState<TransactionApplicationDetails[]>([]);
    const [selectedApplication, setSelectedApplication] =
        useState<TransactionApplicationDetails | null>(null);
    const { showSuccess, showFailure } = useAPIResponse();

    const refreshApplicationsTable = useCallback(async () => {
        try {
            const responseData = await getApplications({ page: 1, limit: 100 });
            setApplications(responseData.transaction_applications || []);
            setSelectedApplication(null);
        } catch (error: unknown) {
            if (!isNotFoundError(error)) {
                showFailure(getErrorMessage(error, "Applications could not be fetched"));
            }
            setApplications([]);
            setSelectedApplication(null);
        }
    }, [showFailure]);

    const handleDeleteApplication = useCallback(
        async (applicationId: string) => {
            try {
                const responseData = await deleteApplication(applicationId);
                showSuccess(responseData.message || "Application is deleted", 3000);
                await refreshApplicationsTable();
            } catch (error: unknown) {
                showFailure(getErrorMessage(error, "Application could not be deleted"));
            }
        },
        [refreshApplicationsTable, showSuccess, showFailure]
    );

    useEffect(() => {
        let active = true;
        async function load() {
            try {
                const responseData = await getApplications({ page: 1, limit: 100 });
                if (active) {
                    setApplications(responseData.transaction_applications || []);
                    setSelectedApplication(null);
                }
            } catch (error: unknown) {
                if (active) {
                    if (!isNotFoundError(error)) {
                        showFailure(getErrorMessage(error, "Applications could not be fetched"));
                    }
                    setApplications([]);
                    setSelectedApplication(null);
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
                <h2 className="text-base/7 font-semibold text-white">Applications</h2>
                <p className="mt-1 text-sm/6 text-gray-400">
                    Find, Create, Update or Delete your transaction applications from here.
                </p>
            </div>
            {selectedApplication != null ? (
                <UpdateApplication
                    key={selectedApplication.id}
                    existingDetails={selectedApplication}
                    refreshTableFunction={refreshApplicationsTable}
                />
            ) : (
                <AddApplication refreshTableFunction={refreshApplicationsTable} />
            )}

            <hr className="mt-4 mb-2" />
            <ListApplications
                applications={applications}
                onEditApplication={(selected) => setSelectedApplication(selected)}
                onDeleteApplication={handleDeleteApplication}
            />
        </>
    );
}

export default Applications;
