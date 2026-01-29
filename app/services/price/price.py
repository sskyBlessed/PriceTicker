from typing import Optional

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeMeta

from app.crud.price.price import create_tick, get_all_by_ticker, get_last_price, get_prices_by_time
from app.dependencies import async_get_db
from app.models.price.price import PriceTick
from app.schemas.price.price import PriceTickCreate, PriceTickGet


class PriceService:
    model: DeclarativeMeta = PriceTick

    def __init__(self, db: AsyncSession = Depends(async_get_db)):
        self.db: AsyncSession = db

    async def create(
        self,
        tick_data: PriceTickCreate,
    ) -> PriceTickGet:
        tick: PriceTick = await create_tick(self.db, tick_data)
        return PriceTickGet.model_validate(tick)

    async def get_all(
        self,
        ticker: str,
    ) -> list[PriceTickGet]:

        prices: list[PriceTick] = await get_all_by_ticker(self.db, ticker)
        return [PriceTickGet.model_validate(price) for price in prices]

    async def get_by_time(
        self,
        ticker: str,
        time_from: Optional[int] = None,
        time_to: Optional[int] = None,
    ) -> list[PriceTickGet]:

        prices: list[PriceTick] = await get_prices_by_time(self.db, ticker, time_from, time_to)
        return [PriceTickGet.model_validate(price) for price in prices]

    async def get_last(
        self,
        ticker=str,
    ) -> PriceTickGet:
        price: PriceTick = await get_last_price(self.db, ticker)
        return PriceTickGet.model_validate(price)
