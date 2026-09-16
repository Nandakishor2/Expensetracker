import asyncio
import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from Connections.MongoDB import initializeConnection, getMongoDBConnection, closeConnection

async def inspect_db():
    await initializeConnection()
    db = getMongoDBConnection()
    collections = await db.list_collection_names()
    print("Collections in DB:", collections)
    for col_name in sorted(collections):
        col = db[col_name]
        count = await col.count_documents({})
        print(f"\n==========================================")
        print(f"Collection: {col_name} (Count: {count})")
        print(f"==========================================")
        cursor = col.find({})
        docs = await cursor.to_list(length=200)
        for doc in docs:
            # Clean up _id for printing
            doc_info = {k: str(v) for k, v in doc.items() if k != "_id"}
            print(f"  Doc: {doc_info}")
    await closeConnection()

if __name__ == "__main__":
    asyncio.run(inspect_db())
