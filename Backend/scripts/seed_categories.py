import asyncio
import os
import sys
import uuid
from datetime import datetime, timezone

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Connections.MongoDB import initializeConnection, getMongoDBConnection, closeConnection

DEFAULT_CATEGORIES = [
    {
        "categoryName": "Food & Dining",
        "description": "Daily food, groceries, restaurants, and dining expenses",
        "activeStatus": True
    },
    {
        "categoryName": "Bills & Utilities",
        "description": "Electricity, water, gas, broadband, and mobile bills",
        "activeStatus": True
    },
    {
        "categoryName": "Housing & Rent",
        "description": "Rent, maintenance, home repairs, and furnishings",
        "activeStatus": True
    },
    {
        "categoryName": "Transportation",
        "description": "Fuel, public transit, cab fares, and vehicle servicing",
        "activeStatus": True
    },
    {
        "categoryName": "Healthcare & Medical",
        "description": "Doctor appointments, medicines, lab tests, and health insurance",
        "activeStatus": True
    },
    {
        "categoryName": "Shopping & Personal",
        "description": "Clothing, electronics, personal care, and household items",
        "activeStatus": True
    },
    {
        "categoryName": "Entertainment & Leisure",
        "description": "Movies, streaming subscriptions, vacations, and recreation",
        "activeStatus": True
    },
    {
        "categoryName": "Investments & Savings",
        "description": "Mutual funds, stocks, fixed deposits, and gold investments",
        "activeStatus": True
    },
    {
        "categoryName": "Education & Learning",
        "description": "Books, tuition, courses, and skill development",
        "activeStatus": True
    },
    {
        "categoryName": "Gifts & Donations",
        "description": "Gifts for friends/family, charity, and donations",
        "activeStatus": True
    },
    {
        "categoryName": "Miscellaneous",
        "description": "Other miscellaneous and unforeseen expenses",
        "activeStatus": True
    }
]

async def seed_categories():
    await initializeConnection()
    db = getMongoDBConnection()
    categories_col = db["Categories"]
    
    print("--- Checking and Seeding Standard Categories ---")
    
    inserted_count = 0
    now_utc = datetime.now(timezone.utc)
    
    for cat in DEFAULT_CATEGORIES:
        # Check if category with this name already exists
        existing = await categories_col.find_one({"categoryName": cat["categoryName"]})
        if not existing:
            doc = {
                "categoryID": str(uuid.uuid4()),
                "categoryName": cat["categoryName"],
                "description": cat["description"],
                "activeStatus": cat["activeStatus"],
                "createdDate": now_utc,
                "updatedDate": None
            }
            await categories_col.insert_one(doc)
            inserted_count += 1
            print(f"  + Inserted category: {cat['categoryName']}")
        else:
            print(f"  = Category already exists: {cat['categoryName']}")
            
    print(f"\n--- Seeding Completed: {inserted_count} categories inserted ---")
    await closeConnection()

if __name__ == "__main__":
    asyncio.run(seed_categories())
