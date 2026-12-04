export type ExpenseCategory =
    | "GROCERIES"
    | "RESTAURANTS_DINING"
    | "FOOD_DELIVERY"
    | "CAFE_SNACKS"
    | "RENT"
    | "HOME_MAINTENANCE"
    | "ELECTRICITY"
    | "WATER_GAS"
    | "INTERNET_WIFI"
    | "MOBILE_RECHARGE"
    | "DOMESTIC_HELP"
    | "FUEL"
    | "PUBLIC_TRANSIT"
    | "CAB_AUTO"
    | "VEHICLE_MAINTENANCE"
    | "TOLL_PARKING"
    | "FLIGHTS_TRAINS"
    | "HOTELS_STAYS"
    | "CLOTHING_APPAREL"
    | "ELECTRONICS_GADGETS"
    | "HOME_FURNISHINGS"
    | "PERSONAL_CARE_GROOMING"
    | "MEDICAL_DOCTOR"
    | "PHARMACY_MEDICINES"
    | "FITNESS_GYM"
    | "EMI_LOAN_REPAYMENT"
    | "CREDIT_CARD_BILL"
    | "INSURANCE_PREMIUM"
    | "TAXES_FEES"
    | "BANK_CHARGES"
    | "MUTUAL_FUNDS_SIP"
    | "STOCKS_EQUITY"
    | "FD_RD_GOLD"
    | "OTT_SUBSCRIPTIONS"
    | "MOVIES_EVENTS"
    | "GAMING"
    | "BOOKS_HOBBIES"
    | "EDUCATION_COURSES"
    | "GIFTS_DONATIONS"
    | "FAMILY_SUPPORT"
    | "PET_CARE"
    | "LENDING"
    | "CASH_WITHDRAWAL"
    | "MISCELLANEOUS";

export type ExpenditureDetails = {
    id: string;
    expenditure_category: ExpenseCategory;
    expenditure_description: string;
    is_recurring: boolean;
    is_active: boolean;
    created_at: string;
    updated_at: string;
};

export type CreateExpenditure = {
    expenditure_category: ExpenseCategory | "";
    expenditure_description: string;
    is_recurring: boolean;
    is_active: boolean;
};

export type UpdateExpenditure = Partial<{
    expenditure_category: ExpenseCategory;
    expenditure_description: string;
    is_recurring: boolean;
    is_active: boolean;
}>;

export type GetExpenditureDetailsResponse = {
    message: string;
    status_code: number;
    expenditures?: ExpenditureDetails[];
    expenditure?: ExpenditureDetails;
};

export type CreateExpenditureResponse = {
    message: string;
    status_code: number;
    expenditure: ExpenditureDetails;
};

export type UpdateExpenditureStatusResponse = CreateExpenditureResponse;

export type DeleteExpenditureResponse = {
    message: string;
    status_code: number;
};
