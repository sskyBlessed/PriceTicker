from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class PriceTickGet(BaseModel):
    created_at: int

    id: UUID
    ticker: str | None
    price: float | None

    model_config = ConfigDict(from_attributes=True)


class PriceTickCreate(BaseModel):
    ticker: str = Field(max_length=16)
    price: float = Field()
