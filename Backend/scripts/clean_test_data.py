import asyncio
import os
import sys
import re

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Connections.MongoDB import initializeConnection, getMongoDBConnection, closeConnection

async def clean_test_data():
    await initializeConnection()
    db = getMongoDBConnection()
    
    print("--- Starting Test Data Cleanup ---")
    
    # 1. Accounts
    acc_filter = {
        "$or": [
            {"accountID": {"$regex": "^ACC-", "$options": "i"}},
            {"bankName": {"$regex": "State Bank of India", "$options": "i"}}
        ]
    }
    acc_res = await db["Accounts"].delete_many(acc_filter)
    print(f"Deleted {acc_res.deleted_count} test Accounts.")

    # 2. Bills
    bills_filter = {
        "organization": {"$regex": "^Water Corp", "$options": "i"}
    }
    bills_res = await db["Bills"].delete_many(bills_filter)
    print(f"Deleted {bills_res.deleted_count} test Bills.")

    # 3. Categories (only clean test generated categories, preserve standard seeded categories)
    cat_filter = {
        "$or": [
            {"categoryName": {"$regex": "^Food & Dining [0-9a-f]{4}", "$options": "i"}},
            {"categoryName": {"$regex": "Utilities & Bills Test", "$options": "i"}}
        ]
    }
    cat_res = await db["Categories"].delete_many(cat_filter)
    print(f"Deleted {cat_res.deleted_count} test Categories.")

    # 4. CreditHistory
    credit_filter = {
        "$or": [
            {"peopleID": {"$regex": "^PEOPLE-", "$options": "i"}},
            {"purpose": {"$regex": "(Medical Help|Updated medical|Datetime Test|None Datetime Test)", "$options": "i"}}
        ]
    }
    credit_res = await db["CreditHistory"].delete_many(credit_filter)
    print(f"Deleted {credit_res.deleted_count} test CreditHistory.")

    # 5. IncomeSource
    income_filter = {
        "$or": [
            {"accountID": {"$regex": "^ACC-", "$options": "i"}},
            {"sourceName": {"$regex": "(Salary [0-9a-f]{4}|Salary \\(Bonus Included\\))", "$options": "i"}}
        ]
    }
    income_res = await db["IncomeSource"].delete_many(income_filter)
    print(f"Deleted {income_res.deleted_count} test IncomeSource.")

    # 6. Loans
    loans_filter = {
        "$or": [
            {"loanID": {"$regex": "^LOAN-", "$options": "i"}},
            {"companyName": {"$regex": "^Bank of America", "$options": "i"}}
        ]
    }
    loans_res = await db["Loans"].delete_many(loans_filter)
    print(f"Deleted {loans_res.deleted_count} test Loans.")

    # 7. People
    people_filter = {
        "$or": [
            {"name": {"$regex": "^Jane Doe", "$options": "i"}},
            {"email": {"$regex": "^test-", "$options": "i"}}
        ]
    }
    people_res = await db["People"].delete_many(people_filter)
    print(f"Deleted {people_res.deleted_count} test People.")

    # 8. Schedules
    schedules_filter = {
        "name": {"$regex": "^Utility Bill Payment", "$options": "i"}
    }
    schedules_res = await db["Schedules"].delete_many(schedules_filter)
    print(f"Deleted {schedules_res.deleted_count} test Schedules.")

    # 9. Transactions
    tx_filter = {
        "description": {"$regex": "^Dinner at restaurant", "$options": "i"}
    }
    tx_res = await db["Transactions"].delete_many(tx_filter)
    print(f"Deleted {tx_res.deleted_count} test Transactions.")

    print("--- Test Data Cleanup Complete ---")
    await closeConnection()

if __name__ == "__main__":
    asyncio.run(clean_test_data())
