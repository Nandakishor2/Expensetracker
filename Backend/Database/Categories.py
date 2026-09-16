from datetime import datetime, timezone
from pymongo.asynchronous.database import AsyncDatabase
from Connections.MongoDB import getMongoDBConnection
from Schema.Categories import CategorySchema
from pymongo import ReturnDocument
from Exceptions.pymongo import DatabaseWriteException, DatabaseReadException, DatabaseUpdateException, DuplicateKeyException, DatabaseDeleteException
from Exceptions.resource import ResourceNotFoundException
import logging
from pymongo.errors import DuplicateKeyError
from Models.Categories import UpdateCategory, CategoryFilter
from typing import Optional

async def insertCategoryDetails(categoryDetails: CategorySchema) -> str:
    try:
        mongoDB = getMongoDBConnection()
        doc = categoryDetails.model_dump()
        if not doc.get("createdDate"):
            doc["createdDate"] = datetime.now(timezone.utc)
        await mongoDB["Categories"].insert_one(doc)
        return categoryDetails.categoryID

    except DuplicateKeyError as e:
        logging.exception(str(e))
        raise DuplicateKeyException(message="Category Already Exists")
    except Exception as e:
        logging.exception(str(e))
        raise DatabaseWriteException(message=str(e))

async def findCategoryDetails(categoryID: str) -> dict:
    try:
        mongoDB = getMongoDBConnection()
        categoryDetails: dict | None = await mongoDB["Categories"].find_one(
            {"categoryID": categoryID}
        )

        if categoryDetails is None:
            raise ResourceNotFoundException(message="Category Not Found")

        return categoryDetails

    except ResourceNotFoundException:
        logging.warning("Could not find category Details for the given categoryID")
        raise
    except Exception as e:
        logging.exception("Issue while finding category Details")
        raise DatabaseReadException(message="Issue while finding category Details")

async def findCategoryByKey(key: str) -> dict:
    try:
        mongoDB = getMongoDBConnection()
        categoryDetails: dict | None = await mongoDB["Categories"].find_one(
            {"key": key.upper()}
        )

        if categoryDetails is None:
            raise ResourceNotFoundException(message="Category Not Found")

        return categoryDetails

    except ResourceNotFoundException:
        logging.warning(f"Could not find category details for key: {key}")
        raise
    except Exception as e:
        logging.exception("Issue while finding category details by key")
        raise DatabaseReadException(message="Issue while finding category details by key")

async def getAllCategoryDetails(filters: Optional[CategoryFilter] = None) -> list[dict]:
    try:
        mongoDB = getMongoDBConnection()
        query = {}
        if filters:
            if filters.activeStatus is not None:
                query["activeStatus"] = filters.activeStatus
            if filters.categoryName:
                query["categoryName"] = {"$regex": filters.categoryName, "$options": "i"}
            if filters.key:
                query["key"] = filters.key.upper()
            if filters.type:
                query["type"] = {"$regex": f"^{filters.type}$", "$options": "i"}

        categoryDetailsList = await mongoDB["Categories"].find(query).to_list(length=None)

        if categoryDetailsList is None:
            raise ResourceNotFoundException(message="No Categories were found.")

        return categoryDetailsList
    except ResourceNotFoundException:
        logging.warning("No categories were found.")
        raise
    except Exception as e:
        logging.exception("Issue while finding category Details")
        raise DatabaseReadException(message="Issue while finding category Details")

async def updateCategoryDetails(categoryID: str, categoryDetails: UpdateCategory) -> dict:
    try:
        mongoDB: AsyncDatabase = getMongoDBConnection()
        existingCategoryDetails: dict = categoryDetails.model_dump(exclude_unset=True, exclude_defaults=True)
        existingCategoryDetails["updatedDate"] = datetime.now(timezone.utc)

        updatedCategoryDetails: dict = await mongoDB["Categories"].find_one_and_update(
            {"categoryID": categoryID},
            {
                "$set": existingCategoryDetails
            },
            return_document=ReturnDocument.AFTER
        )

        if updatedCategoryDetails is None:
            raise ResourceNotFoundException(message="Category Not Found")

        return updatedCategoryDetails

    except ResourceNotFoundException:
        logging.warning("Could not find category Details for the given categoryID")
        raise
    except Exception as e:
        logging.exception("Could not update category records")
        raise DatabaseUpdateException(message="Could not update category records.") from e

async def deleteCategoryDetails(categoryID: str) -> bool:
    try:
        mongoDB = getMongoDBConnection()

        deletedCategory = await mongoDB["Categories"].find_one_and_delete(
            {"categoryID": categoryID}
        )

        if deletedCategory is None:
            raise ResourceNotFoundException(message="Category Not Found")

        return True
    except ResourceNotFoundException:
        logging.warning("Could not find category Details for the given categoryID")
        raise
    except Exception as e:
        logging.exception("Could not delete category records")
        raise DatabaseDeleteException(message="Could not delete category records.") from e
