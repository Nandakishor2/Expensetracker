from pydantic import BaseModel, Field


class PaginationParameters(BaseModel):
    page: int = Field(default=1, ge=1, description="Page number")
    limit: int = Field(default=10, ge=1, le=100, description="Items per page")

    @property
    def page_number(self) -> int:
        return self.page

    @property
    def page_size(self) -> int:
        return self.limit
