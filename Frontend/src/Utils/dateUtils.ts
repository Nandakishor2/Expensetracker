/**
 * Utility functions to format UTC timestamps to IST (Indian Standard Time, UTC+5:30)
 */

export function formatToIST(dateInput?: string | Date | null): string {
    if (!dateInput) return "-";
    try {
        const date = typeof dateInput === "string" ? new Date(dateInput) : dateInput;
        if (isNaN(date.getTime())) return "-";

        return new Intl.DateTimeFormat("en-IN", {
            timeZone: "Asia/Kolkata",
            day: "2-digit",
            month: "short",
            year: "numeric",
            hour: "2-digit",
            minute: "2-digit",
            second: "2-digit",
            hour12: true
        }).format(date);
    } catch {
        return "-";
    }
}

export function formatToISTDateOnly(dateInput?: string | Date | null): string {
    if (!dateInput) return "-";
    try {
        const date = typeof dateInput === "string" ? new Date(dateInput) : dateInput;
        if (isNaN(date.getTime())) return "-";

        return new Intl.DateTimeFormat("en-IN", {
            timeZone: "Asia/Kolkata",
            day: "2-digit",
            month: "short",
            year: "numeric"
        }).format(date);
    } catch {
        return "-";
    }
}

/**
 * Formats a date or UTC string to YYYY-MM-DD in IST (Asia/Kolkata) for HTML date picker inputs
 */
export function formatToISTDateInput(dateInput?: string | Date | null): string {
    if (!dateInput) return "";
    try {
        const date = typeof dateInput === "string" ? new Date(dateInput) : dateInput;
        if (isNaN(date.getTime())) return "";

        const formatter = new Intl.DateTimeFormat("en-CA", {
            timeZone: "Asia/Kolkata",
            year: "numeric",
            month: "2-digit",
            day: "2-digit"
        });
        return formatter.format(date);
    } catch {
        return "";
    }
}

