import asyncio
import os
import sys
import uuid
from datetime import datetime, timezone

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Connections.MongoDB import initializeConnection, getMongoDBConnection, closeConnection

DEFAULT_CATEGORIES = [
    {
        "key": "SALARY",
        "categoryName": "Salary",
        "type": "INCOME",
        "description": "Regular salary income",
        "activeStatus": True
    },
    {
        "key": "FREELANCE",
        "categoryName": "Freelance",
        "type": "INCOME",
        "description": "Freelance income",
        "activeStatus": True
    },
    {
        "key": "RENT",
        "categoryName": "Rent",
        "type": "BILL",
        "description": "House rent",
        "activeStatus": True
    },
    {
        "key": "ELECTRICITY",
        "categoryName": "Electricity",
        "type": "BILL",
        "description": "Electricity bill",
        "activeStatus": True
    },
    {
        "key": "WATER",
        "categoryName": "Water",
        "type": "BILL",
        "description": "Water bill",
        "activeStatus": True
    },
    {
        "key": "PERSONAL_LOAN",
        "categoryName": "Personal Loan",
        "type": "LOAN",
        "description": "Personal loan payment",
        "activeStatus": True
    },
    {
        "key": "HOME_LOAN",
        "categoryName": "Home Loan",
        "type": "LOAN",
        "description": "Home loan payment",
        "activeStatus": True
    },
    {
        "key": "FOOD_DINING",
        "categoryName": "Food & Dining",
        "type": "EXPENSE",
        "description": "Daily food, groceries, restaurants, and dining expenses",
        "activeStatus": True
    },
    {
        "key": "TRANSPORTATION",
        "categoryName": "Transportation",
        "type": "EXPENSE",
        "description": "Fuel, public transit, cab fares, and vehicle servicing",
        "activeStatus": True
    },
    {
        "key": "HEALTHCARE_MEDICAL",
        "categoryName": "Healthcare & Medical",
        "type": "EXPENSE",
        "description": "Doctor appointments, medicines, lab tests, and health insurance",
        "activeStatus": True
    },
    {
        "key": "SHOPPING_PERSONAL",
        "categoryName": "Shopping & Personal",
        "type": "EXPENSE",
        "description": "Clothing, electronics, personal care, and household items",
        "activeStatus": True
    },
    {
        "key": "ENTERTAINMENT_LEISURE",
        "categoryName": "Entertainment & Leisure",
        "type": "EXPENSE",
        "description": "Movies, streaming subscriptions, vacations, and recreation",
        "activeStatus": True
    },
    {
        "key": "INVESTMENTS_SAVINGS",
        "categoryName": "Investments & Savings",
        "type": "INVESTMENT",
        "description": "Mutual funds, stocks, fixed deposits, and gold investments",
        "activeStatus": True
    },
    {
        "key": "EDUCATION_LEARNING",
        "categoryName": "Education & Learning",
        "type": "EXPENSE",
        "description": "Books, tuition, courses, and skill development",
        "activeStatus": True
    },
    {
        "key": "GIFTS_DONATIONS",
        "categoryName": "Gifts & Donations",
        "type": "EXPENSE",
        "description": "Gifts for friends/family, charity, and donations",
        "activeStatus": True
    },
    {
        "key": "MISCELLANEOUS",
        "categoryName": "Miscellaneous",
        "type": "EXPENSE",
        "description": "Other miscellaneous and unforeseen expenses",
        "activeStatus": True
    }
]

async def seed_categories():
    await initializeConnection()
    db = getMongoDBConnection()
    categories_col = db["Categories"]
    
    print("--- Resetting and Seeding Categories Collection ---")
    
    # Clear existing categories collection
    deleted_result = await categories_col.delete_many({})
    print(f"  - Cleared {deleted_result.deleted_count} existing category documents.")
    
    inserted_count = 0
    now_utc = datetime.now(timezone.utc)
    
    for cat in DEFAULT_CATEGORIES:
        doc = {
            "categoryID": str(uuid.uuid4()),
            "key": cat["key"],
            "categoryName": cat["categoryName"],
            "type": cat["type"],
            "description": cat["description"],
            "activeStatus": cat["activeStatus"],
            "createdDate": now_utc,
            "updatedDate": None
        }
        await categories_col.insert_one(doc)
        inserted_count += 1
        print(f"  + Inserted category key={cat['key']}, name={cat['categoryName']}, type={cat['type']}")
            
    print(f"\n--- Seeding Completed: {inserted_count} categories inserted ---")
    await closeConnection()

if __name__ == "__main__":
    asyncio.run(seed_categories())
