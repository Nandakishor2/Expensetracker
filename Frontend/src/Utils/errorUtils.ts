export type ApiError = {
    message?: string;
    statusCode?: number;
};

export function isNotFoundError(error: unknown): boolean {
    return (
        typeof error === "object" &&
        error !== null &&
        "statusCode" in error &&
        (error as ApiError).statusCode === 404
    );
}

export function getErrorMessage(error: unknown, fallback: string): string {
    if (
        typeof error === "object" &&
        error !== null &&
        "message" in error &&
        typeof (error as ApiError).message === "string" &&
        (error as ApiError).message
    ) {
        return (error as ApiError).message as string;
    }
    if (error instanceof Error && error.message) {
        return error.message;
    }
    return fallback;
}
