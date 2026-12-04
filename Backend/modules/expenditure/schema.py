from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCategory(str, Enum):
    # 1. Food & Dining
    GROCERIES = "GROCERIES"
    RESTAURANTS_DINING = "RESTAURANTS_DINING"
    FOOD_DELIVERY = "FOOD_DELIVERY"
    CAFE_SNACKS = "CAFE_SNACKS"

    # 2. Housing & Utilities
    RENT = "RENT"
    HOME_MAINTENANCE = "HOME_MAINTENANCE"
    ELECTRICITY = "ELECTRICITY"
    WATER_GAS = "WATER_GAS"
    INTERNET_WIFI = "INTERNET_WIFI"
    MOBILE_RECHARGE = "MOBILE_RECHARGE"
    DOMESTIC_HELP = "DOMESTIC_HELP"  # Maid, cook, driver

    # 3. Transport & Travel
    FUEL = "FUEL"
    PUBLIC_TRANSIT = "PUBLIC_TRANSIT"  # Metro, bus, local train
    CAB_AUTO = "CAB_AUTO"  # Uber, Ola, Rapido
    VEHICLE_MAINTENANCE = "VEHICLE_MAINTENANCE"
    TOLL_PARKING = "TOLL_PARKING"  # FASTag
    FLIGHTS_TRAINS = "FLIGHTS_TRAINS"
    HOTELS_STAYS = "HOTELS_STAYS"

    # 4. Shopping & Lifestyle
    CLOTHING_APPAREL = "CLOTHING_APPAREL"
    ELECTRONICS_GADGETS = "ELECTRONICS_GADGETS"
    HOME_FURNISHINGS = "HOME_FURNISHINGS"
    PERSONAL_CARE_GROOMING = "PERSONAL_CARE_GROOMING"

    # 5. Health & Wellness
    MEDICAL_DOCTOR = "MEDICAL_DOCTOR"
    PHARMACY_MEDICINES = "PHARMACY_MEDICINES"
    FITNESS_GYM = "FITNESS_GYM"

    # 6. Bills, Finance & Obligations
    EMI_LOAN_REPAYMENT = "EMI_LOAN_REPAYMENT"
    CREDIT_CARD_BILL = "CREDIT_CARD_BILL"
    INSURANCE_PREMIUM = "INSURANCE_PREMIUM"
    TAXES_FEES = "TAXES_FEES"
    BANK_CHARGES = "BANK_CHARGES"

    # 7. Investments & Savings (Outflows)
    MUTUAL_FUNDS_SIP = "MUTUAL_FUNDS_SIP"
    STOCKS_EQUITY = "STOCKS_EQUITY"
    FD_RD_GOLD = "FD_RD_GOLD"

    # 8. Entertainment & Subscriptions
    OTT_SUBSCRIPTIONS = "OTT_SUBSCRIPTIONS"  # Netflix, Spotify, Prime
    MOVIES_EVENTS = "MOVIES_EVENTS"
    GAMING = "GAMING"
    BOOKS_HOBBIES = "BOOKS_HOBBIES"

    # 9. Family, Education & Social
    EDUCATION_COURSES = "EDUCATION_COURSES"
    GIFTS_DONATIONS = "GIFTS_DONATIONS"
    FAMILY_SUPPORT = "FAMILY_SUPPORT"
    PET_CARE = "PET_CARE"
    LENDING = "LENDING"

    # 10. Fallback
    CASH_WITHDRAWAL = "CASH_WITHDRAWAL"
    MISCELLANEOUS = "MISCELLANEOUS"


class Expenditure_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    expenditure_category: ExpenseCategory = Field(
        ..., description="Category of the expenditure"
    )
    expenditure_description: str = Field(
        ...,
        description="Name or description of the expenditure target (e.g., HDFC EMI, Father, BESCOM)",
    )
    is_recurring: bool = Field(
        ..., description="Whether this is a recurring monthly obligation"
    )
    is_active: bool = Field(
        ..., description="Soft-delete flag to archive completed loans or old bills"
    )
    created_at: datetime = Field(
        ..., description="Date and time when the expenditure was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the expenditure was updated"
    )


class Create_Expenditure(BaseModel):
    expenditure_category: ExpenseCategory = Field(
        ...,
        description="Category of the expenditure",
        title="Expenditure Category",
    )
    expenditure_description: str = Field(
        ...,
        description="Name or description of the expenditure target (e.g., HDFC EMI, Father, BESCOM)",
        title="Expenditure Description",
        min_length=1,
        max_length=100,
    )
    is_recurring: bool = Field(
        default=False,
        description="Whether this is a recurring monthly obligation",
        title="Is Recurring",
    )
    is_active: bool = Field(
        default=True,
        description="Soft-delete flag to archive completed loans or old bills",
        title="Is Active",
    )


class Update_Expenditure(BaseModel):
    expenditure_category: Optional[ExpenseCategory] = Field(
        None,
        description="Category of the expenditure",
        title="Expenditure Category",
    )
    expenditure_description: Optional[str] = Field(
        None,
        description="Name or description of the expenditure target (e.g., HDFC EMI, Father, BESCOM)",
        title="Expenditure Description",
        min_length=1,
        max_length=100,
    )
    is_recurring: Optional[bool] = Field(
        None,
        description="Whether this is a recurring monthly obligation",
        title="Is Recurring",
    )
    is_active: Optional[bool] = Field(
        None,
        description="Soft-delete flag to archive completed loans or old bills",
        title="Is Active",
    )