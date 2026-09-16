import pytest
import uuid

# ====================================================
# HELPER FUNCTIONS
# ====================================================

async def createCategory(client) -> str:
    key_val = f"FOOD_TEST_{uuid.uuid4().hex[:4].upper()}"
    payload = {
        "key": key_val,
        "categoryName": f"Food & Dining {uuid.uuid4().hex[:4]}",
        "type": "EXPENSE",
        "description": "Daily food, groceries, and dining expenses",
        "activeStatus": True
    }
    response = await client.post("/categories/", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data.get("statusCode") == 200
    assert "created successfully" in data.get("message", "").lower()
    returned_category_id = data.get("categoryID")
    assert returned_category_id is not None and len(returned_category_id) > 0
    return returned_category_id

async def getCategory(client, categoryID: str, expect_fail: bool = False) -> dict:
    response = await client.get(f"/categories/{categoryID}")
    if expect_fail:
        assert response.status_code == 404
        data = response.json()
        assert "Category Not Found" in data.get("message", "")
        return None
    assert response.status_code == 200
    data = response.json()
    assert data.get("statusCode") == 200
    assert "fetched successfully" in data.get("message", "").lower()
    category = data.get("categoryDetails")
    assert category is not None
    assert category.get("categoryID") == categoryID
    return category

async def updateCategory(client, categoryID: str) -> dict:
    payload = {
        "categoryName": "Utilities & Bills Test",
        "description": "Electricity, Water, Gas, Internet"
    }
    response = await client.put(f"/categories/{categoryID}", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data.get("statusCode") == 200
    assert "updated successfully" in data.get("message", "").lower()
    category = data.get("categoryDetails")
    assert category is not None
    assert category.get("categoryName") == "Utilities & Bills Test"
    assert category.get("description") == "Electricity, Water, Gas, Internet"
    return category

async def deleteCategory(client, categoryID: str) -> None:
    try:
        response = await client.delete(f"/categories/{categoryID}")
        if response.status_code == 200:
            data = response.json()
            assert data.get("statusCode") == 200
            assert "deleted successfully" in data.get("message", "").lower()
    except Exception:
        pass

# ====================================================
# TEST CASES
# ====================================================

@pytest.mark.asyncio
async def test_create_category(client):
    category_id = await createCategory(client)
    try:
        category = await getCategory(client, category_id)
        assert category is not None
        assert category.get("key") is not None
    finally:
        await deleteCategory(client, category_id)

@pytest.mark.asyncio
async def test_get_category(client):
    category_id = await createCategory(client)
    try:
        category = await getCategory(client, category_id)
        assert "Food & Dining" in category.get("categoryName")
        assert category.get("description") == "Daily food, groceries, and dining expenses"
        assert category.get("activeStatus") is True
    finally:
        await deleteCategory(client, category_id)

@pytest.mark.asyncio
async def test_get_category_by_key(client):
    category_id = await createCategory(client)
    try:
        category = await getCategory(client, category_id)
        key = category.get("key")
        res = await client.get(f"/categories/by-key/{key}")
        assert res.status_code == 200
        data = res.json()
        assert data.get("categoryDetails", {}).get("key") == key
    finally:
        await deleteCategory(client, category_id)

@pytest.mark.asyncio
async def test_update_category(client):
    category_id = await createCategory(client)
    try:
        await updateCategory(client, category_id)
        category = await getCategory(client, category_id)
        assert category.get("categoryName") == "Utilities & Bills Test"
        assert category.get("description") == "Electricity, Water, Gas, Internet"
    finally:
        await deleteCategory(client, category_id)

@pytest.mark.asyncio
async def test_delete_category(client):
    category_id = await createCategory(client)
    await deleteCategory(client, category_id)
    await getCategory(client, category_id, expect_fail=True)
