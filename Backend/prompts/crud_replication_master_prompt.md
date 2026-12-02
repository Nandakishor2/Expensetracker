# Master Prompt: CRUD Architecture & Coding Style Replication

## Role & Objective

Act as a Principal Backend Architect and Senior Python/FastAPI Engineer. Your task is to analyze the provided CRUD implementation (models, schemas, repositories/services, routers, dependencies, and tests) and generate a comprehensive, self-contained **Architectural Blueprint & Coding Style Specification** in Markdown format.

This specification will serve as the single source of truth for generating new CRUD modules in this codebase. Every generated module must be indistinguishable from the original in architecture, naming, typing, error handling, and stylistic patterns.

---

## Step 1: Exhaustive Extraction Rules

Analyze the provided reference code and document **every single detail** across the following dimensions. Do not summarize or skip subtle conventions.

### 1. Project & Directory Structure

- Exact file paths, module naming conventions (e.g., singular vs. plural, snake_case), and layer separation (e.g., `models/`, `schemas/`, `services/`, `repositories/`, `api/v1/endpoints/`).
- Import ordering, grouping (standard library, third-party, local application), and aliasing conventions (e.g., `from sqlalchemy import Enum as SQLEnum`).

### 2. Database Layer (SQLAlchemy)

- Base class inheritance, mixins (e.g., `TimestampMixin`, `UUIDMixin`), and `__tablename__` conventions.
- SQLAlchemy version patterns (e.g., 2.0 `Mapped` & `mapped_column` vs. 1.4 `Column`).
- Primary key types (UUID, Integer, BigInteger), server defaults, nullable rules, indexing, unique constraints, and foreign key `ondelete` behaviors.
- Enum definitions (`str, enum.Enum`), `name` parameters, and `values_callable` usage.
- Relationship definitions (`relationship`, `back_populates`, `lazy` loading strategies like `selectin` or `joined`).

### 3. Validation & Serialization Layer (Pydantic)

- Schema naming hierarchy (e.g., `EntityBase`, `EntityCreate`, `EntityUpdate`, `EntityInDB`, `EntityResponse`).
- Pydantic version patterns (e.g., `model_config = ConfigDict(from_attributes=True)` vs. `class Config`).
- Field validation rules (`Field(...)`, regex, min/max lengths, custom `@field_validator` or `@model_validator` methods).
- Optionality and partial update handling (e.g., `exclude_unset=True`).

### 4. Business Logic & Data Access Layer (Service / Repository)

- Synchronous vs. Asynchronous execution (`Session` vs. `AsyncSession`, `await`, `db.execute(select(...))` vs. `db.query(...)`).
- Transaction management (`commit()`, `flush()`, `refresh()`, rollback handling).
- Pagination, filtering, sorting, and soft-delete patterns (e.g., `is_deleted` or `deleted_at` checks).
- Custom exception classes, domain errors, and how database integrity errors (`IntegrityError`) are caught and translated.

### 5. API & Routing Layer (FastAPI)

- `APIRouter` configuration (prefixes, tags, dependencies).
- Endpoint signatures, HTTP methods, status codes (`status.HTTP_201_CREATED`, `204_NO_CONTENT`), and `response_model` declarations.
- Dependency injection patterns (`Depends(...)` for DB sessions, current user, RBAC permissions, pagination params).
- Docstrings, OpenAPI metadata (`summary`, `description`, `responses`), and logging statements.

### 6. Coding Style & Formatting Fingerprint

- Type annotation strictness (return types on all functions, `Optional[X]` vs. `X | None`).
- Naming conventions for variables, parameters, private helper methods, and constants.
- Docstring style (Google, NumPy, reStructuredText, or inline comments).
- Error message formatting and HTTPException structure.

---

## Step 2: Output Format Requirements

Produce the output as a single, ready-to-save `.md` document structured as follows:

1. **Architecture Overview & File Tree**: Visual layout of where every file lives.
2. **Layer-by-Layer Rules & Conventions**: Explicit bulleted rules for Models, Schemas, Services/Repos, and Routers.
3. **Annotated Reference Templates**: Full, canonical code templates for each layer with `[ENTITY_NAME]` placeholders, preserving exact imports, decorators, type hints, and whitespace.
4. **Strict Anti-Patterns ("Do Nots")**: A checklist of things to avoid based on the codebase's patterns (e.g., "Do not use `db.query()`; always use SQLAlchemy 2.0 `select()`").
5. **Generation Prompt for New Entities**: A ready-to-use prompt snippet at the bottom of the Markdown file that instructs an AI to generate a new CRUD feature strictly adhering to the rules above.

---

## Reference Code Input

Paste your existing CRUD files below this line:

all files are in modules\contact
