from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Credit_Card_Schema


class Credit_Card_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Credit_Card_Response(Credit_Card_Base_Response):
    credit_card: Credit_Card_Schema


class Get_Credit_Card_Details_Response(Credit_Card_Base_Response):
    credit_cards: Optional[list[Credit_Card_Schema]] = Field(
        default=None, description="List of credit cards"
    )
    credit_card: Optional[Credit_Card_Schema] = Field(
        default=None, description="Credit card details"
    )


class Update_Credit_Card_Status_Response(Create_Credit_Card_Response):
    pass


class Delete_Credit_Card_Response(Credit_Card_Base_Response):
    pass
