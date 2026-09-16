import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
import pytest_asyncio
import httpx
from main import app
from httpx import ASGITransport
from Connections.MongoDB import initializeConnection, closeConnection, getMongoDBConnection

BASE_URL = "http://localhost:8000"

@pytest_asyncio.fixture
async def client():
    try:
        async with httpx.AsyncClient(base_url=BASE_URL, timeout=1.0) as check_client:
            res = await check_client.get("/healthCheck")
            if res.status_code == 200:
                async with httpx.AsyncClient(base_url=BASE_URL, timeout=10.0) as async_client:
                    yield async_client
                return
    except Exception:
        pass

    await initializeConnection()
    async with httpx.AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as async_client:
        yield async_client
    await closeConnection()

@pytest_asyncio.fixture(autouse=True)
async def cleanup_test_artifacts():
    """Safety net: yield execution and clean any test artifacts created with test prefixes."""
    yield
    # Cleanup any lingering test records if any test raised an uncaught assertion before teardown
    try:
        from scripts.clean_test_data import clean_test_data
        await clean_test_data()
    except Exception:
        pass
