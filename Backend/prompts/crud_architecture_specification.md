# Architectural Blueprint & Coding Style Specification: CRUD Replication Standard

> **Status:** Single Source of Truth for Backend CRUD Modules  
> **Scope:** `Portfolio-Backend` Modular Architecture  
> **Target Frameworks:** FastAPI, SQLAlchemy 2.0 (Async + asyncpg), Pydantic v2  

---

## 1. Architecture Overview & File Tree

The codebase enforces a **domain-driven modular layered architecture**. Every domain feature resides inside its own self-contained sub-package within `modules/` using singular snake_case naming (e.g., `modules/contact/`). Cross-cutting infrastructure concerns (database engine, base models, exceptions, utilities) live in top-level packages (`connections/`, `exceptions/`, `utility/`, `core/`).

```text
Portfolio-Backend/
│
├── connections/                     # Central database connection layer
│   ├── __init__.py                  # Re-exports Base
│   ├── base.py                      # DeclarativeBase declaration
│   └── postgres.py                  # Cloud SQL connector, async engine, AsyncSessionLocal, get_db, translate_db_exception
│
├── core/                            # Application configuration & settings
│   └── settings.py                  # Pydantic BaseSettings loading .env
│
├── exceptions/                      # Unified hierarchical exception system
│   ├── base.py                      # Base_Application_Exception, ErrorType enum
│   └── database.py                  # Database exceptions (NOT_FOUND_EXCEPTION, Integrity_Exception, etc.)
│
├── utility/                         # Shared utilities
│   └── pagination.py                # PaginationParameters schema
│
├── modules/                         # Feature domain modules
│   ├── __init__.py
│   └── [entity_snake]/              # Singular snake_case (e.g., contact)
│       ├── __init__.py              # Package marker
│       ├── model.py                 # SQLAlchemy 2.0 ORM entity model
│       ├── schema.py                # Pydantic input schemas & entity data schema
│       ├── responses.py             # Standardized Pydantic response envelope models
│       ├── repository.py            # Data access layer (async SQLAlchemy queries)
│       ├── service.py               # Business logic & workflow coordination layer
│       ├── api.py                   # FastAPI APIRouter endpoints & dependency injection
│       └── exception.py             # Feature-specific domain exceptions
│
└── main.py                          # Application lifespan & router registration
```

---

## 2. Layer-by-Layer Rules & Conventions

### 2.1 Import Grouping & Ordering
Every file must strictly adhere to standard 3-tier import grouping separated by single blank lines:
1. **Standard Library Imports** (e.g., `uuid`, `logging`, `datetime`, `typing`, `http`, `abc`)
2. **Third-Party Imports** (e.g., `fastapi`, `pydantic`, `sqlalchemy`, `google.cloud.sql`)
3. **Internal Application Imports** (e.g., `connections.*`, `exceptions.*`, `utility.*`, local `.[module]`)

### 2.2 Database Layer (`model.py`)
- **Base Class:** Every ORM model inherits from `connections.base.Base` (`DeclarativeBase`).
- **Table Naming:** `__tablename__ = "[entities]"` (plural, snake_case).
- **SQLAlchemy 2.0 Strict Typing:**
  - Always use `Mapped[T]` and `= mapped_column(...)`.
  - **Never** use legacy `Column(...)` syntax or colon typing without `= mapped_column(...)` (which causes Python 3.14 `ForwardRef` crashes).
- **Primary Key Specification:**
  - Always use `uuid.UUID` as the primary key.
  - Column declaration:
    ```python
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for the [entity]",
    )
    ```
  - Always define explicit `__table_args__ = (PrimaryKeyConstraint("id"),)`.
- **Timestamps:**
  - `created_at`: `Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now(), comment="...")`
  - `updated_at`: `Mapped[datetime] = mapped_column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now(), comment="...")`
  - Explicit comments must be added to all columns via `comment="..."`.

### 2.3 Validation & Serialization Layer (`schema.py`)
- **Pydantic Version:** Pydantic v2 strict.
- **Naming Hierarchy:**
  - `[Entity]_Schema`: Represents the entity data payload returned to consumers. Must configure:
    ```python
    model_config = ConfigDict(from_attributes=True)
    ```
  - `Create_[Entity]`: Request body for creating an entity. Fields marked with `Field(..., description="...", title="...", min_length=...)`.
  - `Update_[Entity]`: Request body for partial updates. Every field is wrapped in `Optional[...] = Field(None, ...)`.
- **Type Annotations:** Use `from typing import Optional`, `uuid.UUID`, `datetime.datetime`, and `pydantic.EmailStr`.

### 2.4 Response Envelope Layer (`responses.py`)
- **Base Response Envelope:**
  Every domain response derives from a domain base envelope:
  ```python
  class [Entity]_Base_Response(BaseModel):
      model_config = ConfigDict(from_attributes=True)
      message: str = Field(..., description="Response Message")
      status_code: int = Field(..., description="Status code for the response")
  ```
- **Envelope Contracts:**
  - `Create_[Entity]_Response([Entity]_Base_Response)`: Contains `[entity]: [Entity]_Schema`.
  - `Get_[Entity]_Details_Response([Entity]_Base_Response)`: Contains `[entities]: Optional[list[[Entity]_Schema]] = Field(default=None)` and `[entity]: Optional[[Entity]_Schema] = Field(default=None)`.
  - `Update_[Entity]_Status_Response(Create_[Entity]_Response)`: Subclasses creation response or returns updated `[entity]: [Entity]_Schema`.
  - `Delete_[Entity]_Response([Entity]_Base_Response)`: Contains status and message confirmation.

### 2.5 Data Access Layer (`repository.py`)
- **Class Pattern:** Defined as `class [Entity]_Repository:`.
- **Initialization:** Dependency-injects an asynchronous session:
  ```python
  def __init__(self, db: AsyncSession):
      self.async_db = db
  ```
- **Asynchronous SQLAlchemy 2.0 Queries:**
  - Select all (paginated):
    ```python
    query = (
        select([Entity])
        .offset((request.page - 1) * request.limit)
        .limit(request.limit)
    )
    result = await self.async_db.execute(query)
    items = list(result.scalars().all())
    ```
  - Select by ID:
    ```python
    query = select([Entity]).where([Entity].id == [entity]_id)
    result = await self.async_db.execute(query)
    item = result.scalar_one_or_none()
    ```
  - Update:
    ```python
    smt = (
        update([Entity])
        .where([Entity].id == [entity]_id)
        .values(**request.model_dump(exclude_defaults=True, exclude_none=True))
        .returning([Entity])
    )
    result = await self.async_db.execute(smt)
    item = result.scalar_one_or_none()
    ```
  - Delete:
    ```python
    smt = (
        delete([Entity])
        .where([Entity].id == [entity]_id)
        .returning([Entity])
    )
    result = await self.async_db.execute(smt)
    item = result.scalar_one_or_none()
    ```
- **Transaction Safety & Refresh:** In mutating methods (`create`, `update`, `delete`), support `commit: bool = True`. Execute `await self.async_db.commit()` and `await self.async_db.refresh(entity)`.
- **Error Handling in Repositories:**
  - If a required record is missing: `raise NOT_FOUND_EXCEPTION(details={}, fe_message="...")`.
  - Catch `SQLAlchemyError`: Log via `logging.exception(...)` and re-raise translated:
    ```python
    except SQLAlchemyError as sqe:
        logging.exception("Error while ...: %s", sqe)
        raise translate_db_exception(sqe) from sqe
    ```

### 2.6 Business Logic & Coordination Layer (`service.py`)
- **Function Naming Convention:**
  - `handle_get_[entity](request: PaginationParameters, db: AsyncSession) -> Get_[Entity]_Details_Response`
  - `handle_create_[entity](request_body: Create_[Entity], db: AsyncSession) -> Create_[Entity]_Response`
  - `handle_update_[entity]([entity]_id: UUID, request_body: Update_[Entity], db: AsyncSession) -> Update_[Entity]_Status_Response`
  - `handle_delete_[entity]([entity]_id: UUID, db: AsyncSession) -> Delete_[Entity]_Response`
- **Entity Hydration:** Convert input Pydantic schemas into SQLAlchemy entity instances before passing to the repository:
  ```python
  entity_instance = [Entity](**request_body.model_dump())
  ```
- **Layered Exception Bubble-Up:**
  ```python
  except Database_Exception as dbe:
      logging.error("Database error while ...: %s", ...)
      raise dbe
  except Exception as e:
      logging.exception("Unexpected error while ...: %s", ...)
      raise
  ```

### 2.7 Routing & API Layer (`api.py`)
- **Router Declaration:**
  ```python
  [entity]_router = APIRouter(prefix="/api/[entity_singular]", tags=["[Entity_Title]"])
  ```
- **Endpoints & HTTP Verbs:**
  - `GET /`: List paginated records (`response_model=Get_[Entity]_Details_Response`).
  - `POST /`: Create single record (`response_model=Create_[Entity]_Response`).
  - `PATCH /{entity_id}`: Partial update single record (`response_model=Update_[Entity]_Status_Response`).
  - `DELETE /{entity_id}`: Remove record (`response_model=Delete_[Entity]_Response`).
- **Dependencies:** Always inject `db: AsyncSession = Depends(get_db)` and `request: PaginationParameters = Depends()` on listing.
- **Serialization Standard:**
  Every route must serialize the response envelope explicitly through `JSONResponse` while maintaining `response_model` for OpenAPI generation:
  ```python
  return JSONResponse(
      content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
      status_code=response.status_code,
  )
  ```
  *(Using `mode="json"` is mandatory to ensure UUID and datetime objects serialize to ISO-8601 strings cleanly).*

---

## 3. Annotated Reference Templates

Use the following canonical templates by substituting `[ENTITY_PASCAL]` (e.g. `Note`), `[ENTITY_SNAKE]` (e.g. `note`), and `[ENTITIES_SNAKE]` (e.g. `notes`).

### 3.1 Model Template (`modules/[entity_snake]/model.py`)

```python
import uuid
from datetime import datetime
from sqlalchemy import PrimaryKeyConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import DateTime, Integer, String, Text

from connections.base import Base


class [ENTITY_PASCAL](Base):
    __tablename__ = "[ENTITIES_SNAKE]"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for the [ENTITY_SNAKE]",
    )
    title: Mapped[str] = mapped_column(
        String, nullable=False, comment="Title of the [ENTITY_SNAKE]"
    )
    description: Mapped[str] = mapped_column(
        Text, nullable=False, comment="Detailed description of the [ENTITY_SNAKE]"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the [ENTITY_SNAKE] was created",
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the [ENTITY_SNAKE] was updated",
    )

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )
```

### 3.2 Schema Template (`modules/[entity_snake]/schema.py`)

```python
from datetime import datetime
from typing import Optional
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field


class [ENTITY_PASCAL]_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    title: str = Field(..., description="Title of the [ENTITY_SNAKE]")
    description: str = Field(..., description="Detailed description of the [ENTITY_SNAKE]")
    created_at: datetime = Field(..., description="Date and time when the [ENTITY_SNAKE] was created")
    updated_at: datetime = Field(..., description="Date and time when the [ENTITY_SNAKE] was updated")


class Create_[ENTITY_PASCAL](BaseModel):
    title: str = Field(..., description="Title of the [ENTITY_SNAKE]", title="Title", min_length=1)
    description: str = Field(..., description="Detailed description of the [ENTITY_SNAKE]", title="Description", min_length=1)


class Update_[ENTITY_PASCAL](BaseModel):
    title: Optional[str] = Field(None, description="Title of the [ENTITY_SNAKE]", title="Title", min_length=1)
    description: Optional[str] = Field(None, description="Detailed description of the [ENTITY_SNAKE]", title="Description", min_length=1)
```

### 3.3 Responses Template (`modules/[entity_snake]/responses.py`)

```python
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field
from .schema import [ENTITY_PASCAL]_Schema


class [ENTITY_PASCAL]_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_[ENTITY_PASCAL]_Response([ENTITY_PASCAL]_Base_Response):
    [ENTITY_SNAKE]: [ENTITY_PASCAL]_Schema


class Get_[ENTITY_PASCAL]_Details_Response([ENTITY_PASCAL]_Base_Response):
    [ENTITIES_SNAKE]: Optional[list[[ENTITY_PASCAL]_Schema]] = Field(default=None, description="List of [ENTITIES_SNAKE]")
    [ENTITY_SNAKE]: Optional[[ENTITY_PASCAL]_Schema] = Field(default=None, description="[ENTITY_PASCAL] Details")


class Update_[ENTITY_PASCAL]_Status_Response(Create_[ENTITY_PASCAL]_Response):
    pass


class Delete_[ENTITY_PASCAL]_Response([ENTITY_PASCAL]_Base_Response):
    pass
```

### 3.4 Repository Template (`modules/[entity_snake]/repository.py`)

```python
import logging
from uuid import UUID
from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters

from .model import [ENTITY_PASCAL]
from .schema import Create_[ENTITY_PASCAL], Update_[ENTITY_PASCAL]


class [ENTITY_PASCAL]_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_[ENTITIES_SNAKE](self, request: PaginationParameters) -> list[[ENTITY_PASCAL]]:
        try:
            query = (
                select([ENTITY_PASCAL])
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="No [ENTITIES_SNAKE] found")

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("[ENTITY_PASCAL] list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching [ENTITIES_SNAKE]: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_[ENTITY_SNAKE]_by_id(self, [ENTITY_SNAKE]_id: UUID) -> [ENTITY_PASCAL]:
        try:
            query = select([ENTITY_PASCAL]).where([ENTITY_PASCAL].id == [ENTITY_SNAKE]_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="Could not find the [ENTITY_SNAKE].")

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find [ENTITY_SNAKE]: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching [ENTITY_SNAKE]: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_[ENTITY_SNAKE](self, request: [ENTITY_PASCAL], commit: bool = True) -> [ENTITY_PASCAL]:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating [ENTITY_SNAKE]: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_[ENTITY_SNAKE](
        self, [ENTITY_SNAKE]_id: UUID, request: Update_[ENTITY_PASCAL], commit: bool = True
    ) -> [ENTITY_PASCAL]:
        try:
            smt = (
                update([ENTITY_PASCAL])
                .where([ENTITY_PASCAL].id == [ENTITY_SNAKE]_id)
                .values(**request.model_dump(exclude_defaults=True, exclude_none=True))
                .returning([ENTITY_PASCAL])
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="Could not find the [ENTITY_SNAKE] to update.")

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find [ENTITY_SNAKE] to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating [ENTITY_SNAKE]: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_[ENTITY_SNAKE](self, [ENTITY_SNAKE]_id: UUID, commit: bool = True) -> [ENTITY_PASCAL]:
        try:
            smt = (
                delete([ENTITY_PASCAL])
                .where([ENTITY_PASCAL].id == [ENTITY_SNAKE]_id)
                .returning([ENTITY_PASCAL])
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the [ENTITY_SNAKE].",
                    be_message="[ENTITY_PASCAL] not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find [ENTITY_SNAKE]: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting [ENTITY_SNAKE]: %s", sqe)
            raise translate_db_exception(sqe) from sqe
```

### 3.4 Service Template (`modules/[entity_snake]/service.py`)

```python
import logging
from uuid import UUID
from exceptions.database import Database_Exception
from sqlalchemy.ext.asyncio import AsyncSession
from utility.pagination import PaginationParameters

from .model import [ENTITY_PASCAL]
from .repository import [ENTITY_PASCAL]_Repository
from .responses import (
    Create_[ENTITY_PASCAL]_Response,
    Delete_[ENTITY_PASCAL]_Response,
    Get_[ENTITY_PASCAL]_Details_Response,
    Update_[ENTITY_PASCAL]_Status_Response,
)
from .schema import Create_[ENTITY_PASCAL], Update_[ENTITY_PASCAL]


async def handle_get_[ENTITIES_SNAKE](
    request: PaginationParameters, db: AsyncSession
) -> Get_[ENTITY_PASCAL]_Details_Response:
    try:
        repository = [ENTITY_PASCAL]_Repository(db=db)
        items = await repository.get_[ENTITIES_SNAKE](request=request)
        return Get_[ENTITY_PASCAL]_Details_Response(
            message="[ENTITY_PASCAL] details fetched.",
            status_code=200,
            [ENTITIES_SNAKE]=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching [ENTITIES_SNAKE]: %s", request)
        raise dbe
    except Exception as e:
        logging.exception("Some error occurred while fetching [ENTITIES_SNAKE]: %s", request)
        raise


async def handle_create_[ENTITY_SNAKE](
    request_body: Create_[ENTITY_PASCAL], db: AsyncSession
) -> Create_[ENTITY_PASCAL]_Response:
    try:
        repository = [ENTITY_PASCAL]_Repository(db=db)
        entity_instance = [ENTITY_PASCAL](**request_body.model_dump())
        item = await repository.create_[ENTITY_SNAKE](request=entity_instance)
        return Create_[ENTITY_PASCAL]_Response(
            message="[ENTITY_PASCAL] created successfully.",
            status_code=200,
            [ENTITY_SNAKE]=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while creating [ENTITY_SNAKE] with body: %s", request_body)
        raise dbe
    except Exception as e:
        logging.exception("Some error occurred while creating [ENTITY_SNAKE] with body: %s", request_body)
        raise


async def handle_update_[ENTITY_SNAKE](
    [ENTITY_SNAKE]_id: UUID, request_body: Update_[ENTITY_PASCAL], db: AsyncSession
) -> Update_[ENTITY_PASCAL]_Status_Response:
    try:
        repository = [ENTITY_PASCAL]_Repository(db=db)
        item = await repository.update_[ENTITY_SNAKE]([ENTITY_SNAKE]_id, request_body)
        return Update_[ENTITY_PASCAL]_Status_Response(
            message="[ENTITY_PASCAL] is updated",
            status_code=200,
            [ENTITY_SNAKE]=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while updating [ENTITY_SNAKE] with id %s: %s", [ENTITY_SNAKE]_id, request_body)
        raise dbe
    except Exception as e:
        logging.exception("Some error occurred while updating [ENTITY_SNAKE] with id %s: %s", [ENTITY_SNAKE]_id, request_body)
        raise


async def handle_delete_[ENTITY_SNAKE](
    [ENTITY_SNAKE]_id: UUID, db: AsyncSession
) -> Delete_[ENTITY_PASCAL]_Response:
    try:
        repository = [ENTITY_PASCAL]_Repository(db=db)
        await repository.delete_[ENTITY_SNAKE]([ENTITY_SNAKE]_id)
        return Delete_[ENTITY_PASCAL]_Response(
            message="[ENTITY_PASCAL] is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error("Database error while deleting [ENTITY_SNAKE] with id %s", [ENTITY_SNAKE]_id)
        raise dbe
    except Exception as e:
        logging.exception("Some error occurred while deleting [ENTITY_SNAKE] with id %s", [ENTITY_SNAKE]_id)
        raise
```

### 3.5 API Router Template (`modules/[entity_snake]/api.py`)

```python
from uuid import UUID
from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from connections.postgres import get_db
from utility.pagination import PaginationParameters

from .responses import (
    Create_[ENTITY_PASCAL]_Response,
    Delete_[ENTITY_PASCAL]_Response,
    Get_[ENTITY_PASCAL]_Details_Response,
    Update_[ENTITY_PASCAL]_Status_Response,
)
from .schema import Create_[ENTITY_PASCAL], Update_[ENTITY_PASCAL]
from .service import (
    handle_create_[ENTITY_SNAKE],
    handle_delete_[ENTITY_SNAKE],
    handle_get_[ENTITIES_SNAKE],
    handle_update_[ENTITY_SNAKE],
)

[ENTITY_SNAKE]_router = APIRouter(prefix="/api/[ENTITY_SNAKE]", tags=["[ENTITY_PASCAL]"])


@[ENTITY_SNAKE]_router.get("/", response_model=Get_[ENTITY_PASCAL]_Details_Response)
async def get_[ENTITY_SNAKE]_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_[ENTITY_PASCAL]_Details_Response = await handle_get_[ENTITIES_SNAKE](
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@[ENTITY_SNAKE]_router.post("/", response_model=Create_[ENTITY_PASCAL]_Response)
async def create_[ENTITY_SNAKE]_details(
    request: Create_[ENTITY_PASCAL],
    db: AsyncSession = Depends(get_db),
):
    response: Create_[ENTITY_PASCAL]_Response = await handle_create_[ENTITY_SNAKE](
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@[ENTITY_SNAKE]_router.patch("/{[ENTITY_SNAKE]_id}", response_model=Update_[ENTITY_PASCAL]_Status_Response)
async def update_[ENTITY_SNAKE]_details(
    [ENTITY_SNAKE]_id: UUID,
    request: Update_[ENTITY_PASCAL],
    db: AsyncSession = Depends(get_db),
):
    response: Update_[ENTITY_PASCAL]_Status_Response = await handle_update_[ENTITY_SNAKE](
        [ENTITY_SNAKE]_id=[ENTITY_SNAKE]_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@[ENTITY_SNAKE]_router.delete("/{[ENTITY_SNAKE]_id}", response_model=Delete_[ENTITY_PASCAL]_Response)
async def delete_[ENTITY_SNAKE]_details(
    [ENTITY_SNAKE]_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_[ENTITY_PASCAL]_Response = await handle_delete_[ENTITY_SNAKE](
        [ENTITY_SNAKE]_id=[ENTITY_SNAKE]_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
```

---

## 4. Strict Anti-Patterns ("Do Nots")

1. **DO NOT use legacy SQLAlchemy 1.4 syntax:**
   - ❌ Never write `id = Column(UUID, primary_key=True)`.
   - ❌ Never write `db.query(Entity).filter(...)`.
   - ✅ Always use `Mapped[T] = mapped_column(...)` and `await db.execute(select(...))`.

2. **DO NOT place `mapped_column` on the right side of a colon:**
   - ❌ Never write `name: mapped_column(String)`. In Python 3.14 (PEP 649), this turns `mapped_column` into a `ForwardRef` and crashes SQLAlchemy annotation inspection.
   - ✅ Always write `name: Mapped[str] = mapped_column(String, ...)`.

3. **DO NOT use SQLAlchemy ORM Models as field types in Pydantic schemas:**
   - ❌ Never write `class Response(BaseModel): item: MyModel`.
   - ✅ Always define a separate Pydantic representation (e.g., `[Entity]_Schema`) with `model_config = ConfigDict(from_attributes=True)`.

4. **DO NOT return raw Pydantic models directly if custom JSON formatting is required:**
   - ❌ Avoid `return response` without wrapping when `JSONResponse` with custom status codes or dump modes (`mode="json"`) are used across the codebase.
   - ✅ Use `JSONResponse(content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True), status_code=response.status_code)`.

5. **DO NOT perform database operations in the Router or Service layers directly:**
   - ❌ Never execute `select(...)` or `db.add(...)` inside `service.py` or `api.py`.
   - ✅ Data access strictly belongs inside `[Entity]_Repository`.

6. **DO NOT pass Pydantic request bodies directly to `db.add()`:**
   - ❌ Never call `db.add(create_schema)`.
   - ✅ Unpack into the ORM entity first: `entity = [Entity](**create_schema.model_dump())` before calling `repository.create(...)`.

7. **DO NOT leave raw SQLAlchemy errors unhandled in repositories:**
   - ❌ Never let raw `sqlalchemy.exc.*` leak into higher application layers.
   - ✅ Always catch `SQLAlchemyError` and re-raise using `raise translate_db_exception(sqe) from sqe`.

8. **DO NOT use HTTP 204 with a JSON response body:**
   - ❌ Do not return a JSON message with status code `204 No Content` (violates RFC 9110).
   - ✅ Use status `200` when returning a confirmation envelope `{ "message": "...", "status_code": 200 }`.

---

## 5. Generation Prompt for New Entities

Copy and paste the prompt below when generating any new CRUD module in this repository:

```markdown
You are a Principal Backend Architect working on this FastAPI + SQLAlchemy 2.0 async codebase.
Generate a complete, fully functioning CRUD module for an entity named `[ENTITY_PASCAL]` (plural: `[ENTITIES_SNAKE]`, singular snake_case: `[ENTITY_SNAKE]`).

Fields for this entity:
- `id`: UUID (Primary Key, default uuid.uuid4)
- [ADD_FIELD_1]: [TYPE_1] ([NULLABLE_OR_NOT], [COMMENT])
- [ADD_FIELD_2]: [TYPE_2] ([NULLABLE_OR_NOT], [COMMENT])
- `created_at`: datetime (server_default func.now())
- `updated_at`: datetime (server_default func.now(), onupdate func.now())

Strict Generation Rules:
1. Directory path: `modules/[ENTITY_SNAKE]/`
2. Create all required files:
   - `model.py` (inherits from `connections.base.Base`, uses `Mapped[T] = mapped_column(...)`, `__table_args__`)
   - `schema.py` (`[ENTITY_PASCAL]_Schema` with `ConfigDict(from_attributes=True)`, `Create_[ENTITY_PASCAL]`, `Update_[ENTITY_PASCAL]`)
   - `responses.py` (`[ENTITY_PASCAL]_Base_Response`, `Create_[ENTITY_PASCAL]_Response`, `Get_[ENTITY_PASCAL]_Details_Response`, `Update_[ENTITY_PASCAL]_Status_Response`, `Delete_[ENTITY_PASCAL]_Response`)
   - `repository.py` (`[ENTITY_PASCAL]_Repository` using AsyncSession, `select()`, `update()`, `delete()`, `translate_db_exception`, `NOT_FOUND_EXCEPTION`)
   - `service.py` (`handle_get_[ENTITIES_SNAKE]`, `handle_create_[ENTITY_SNAKE]`, `handle_update_[ENTITY_SNAKE]`, `handle_delete_[ENTITY_SNAKE]`)
   - `api.py` (`[ENTITY_SNAKE]_router = APIRouter(prefix="/api/[ENTITY_SNAKE]", tags=["[ENTITY_PASCAL]"])`, returning `JSONResponse(content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True), status_code=response.status_code)`)
   - `__init__.py`
3. Wire the new router into `main.py` using `app.include_router([ENTITY_SNAKE]_router)`.
4. Ensure 100% typing strictness, exact import grouping, and no anti-patterns.
```
