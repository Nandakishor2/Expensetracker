import type { ChangeEvent } from "react";
import SelectGroup from "../Forms/SelectGroup";
import TextGroup from "../Forms/TextGroup";
import type { CreateExpenditure } from "./Types";

type ExpenditureFormFieldsProps = {
    expenditureDetails: CreateExpenditure;
    onChange: (e: ChangeEvent<HTMLInputElement | HTMLSelectElement>) => void;
};

const EXPENSE_CATEGORY_OPTIONS: Record<string, string> = {
    "": "Select Category",
    GROCERIES: "Groceries",
    RESTAURANTS_DINING: "Restaurants & Dining",
    FOOD_DELIVERY: "Food Delivery",
    CAFE_SNACKS: "Cafe & Snacks",
    RENT: "Rent",
    HOME_MAINTENANCE: "Home Maintenance",
    ELECTRICITY: "Electricity",
    WATER_GAS: "Water & Gas",
    INTERNET_WIFI: "Internet & WiFi",
    MOBILE_RECHARGE: "Mobile Recharge",
    DOMESTIC_HELP: "Domestic Help",
    FUEL: "Fuel",
    PUBLIC_TRANSIT: "Public Transit",
    CAB_AUTO: "Cab & Auto",
    VEHICLE_MAINTENANCE: "Vehicle Maintenance",
    TOLL_PARKING: "Toll & Parking",
    FLIGHTS_TRAINS: "Flights & Trains",
    HOTELS_STAYS: "Hotels & Stays",
    CLOTHING_APPAREL: "Clothing & Apparel",
    ELECTRONICS_GADGETS: "Electronics & Gadgets",
    HOME_FURNISHINGS: "Home Furnishings",
    PERSONAL_CARE_GROOMING: "Personal Care & Grooming",
    MEDICAL_DOCTOR: "Medical & Doctor",
    PHARMACY_MEDICINES: "Pharmacy & Medicines",
    FITNESS_GYM: "Fitness & Gym",
    EMI_LOAN_REPAYMENT: "EMI & Loan Repayment",
    CREDIT_CARD_BILL: "Credit Card Bill",
    INSURANCE_PREMIUM: "Insurance Premium",
    TAXES_FEES: "Taxes & Fees",
    BANK_CHARGES: "Bank Charges",
    MUTUAL_FUNDS_SIP: "Mutual Funds & SIP",
    STOCKS_EQUITY: "Stocks & Equity",
    FD_RD_GOLD: "FD, RD & Gold",
    OTT_SUBSCRIPTIONS: "OTT Subscriptions",
    MOVIES_EVENTS: "Movies & Events",
    GAMING: "Gaming",
    BOOKS_HOBBIES: "Books & Hobbies",
    EDUCATION_COURSES: "Education & Courses",
    GIFTS_DONATIONS: "Gifts & Donations",
    FAMILY_SUPPORT: "Family Support",
    PET_CARE: "Pet Care",
    LENDING: "Lending",
    CASH_WITHDRAWAL: "Cash Withdrawal",
    MISCELLANEOUS: "Miscellaneous",
};

function ExpenditureFormFields({
    expenditureDetails,
    onChange,
}: ExpenditureFormFieldsProps) {
    return (
        <>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpExpenditureCategory"
                    name="expenditure_category"
                    labelName="CATEGORY"
                    value={expenditureDetails.expenditure_category}
                    dropdownItems={EXPENSE_CATEGORY_OPTIONS}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <TextGroup
                    id="txtExpenditureDescription"
                    name="expenditure_description"
                    labelName="DESCRIPTION"
                    value={expenditureDetails.expenditure_description}
                    placeholder="E.g. HDFC EMI, BESCOM, Groceries"
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpIsRecurring"
                    name="is_recurring"
                    labelName="RECURRING"
                    value={String(expenditureDetails.is_recurring)}
                    dropdownItems={{ false: "One-Time", true: "Recurring" }}
                    onChange={onChange}
                />
            </div>
            <div className="sm:col-span-3">
                <SelectGroup
                    id="drpExpenditureIsActive"
                    name="is_active"
                    labelName="STATUS"
                    value={String(expenditureDetails.is_active)}
                    dropdownItems={{ true: "Active", false: "Inactive" }}
                    onChange={onChange}
                />
            </div>
        </>
    );
}

export default ExpenditureFormFields;
