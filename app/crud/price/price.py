import logging
from datetime import datetime
from typing import Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.selectable import Select

from app.base.decorators.transaction import async_transaction
from app.models.price.price import PriceTick
from app.schemas.price.price import PriceTickCreate

logger = logging.getLogger(__name__)


async def create_tick(db: AsyncSession, tick_data: PriceTickCreate) -> PriceTick:
    tick_data_dict = tick_data.model_dump()

    tick: PriceTick = PriceTick(**tick_data_dict)
    db.add(tick)
    await db.commit()
    await db.refresh(tick)
    return tick


async def get_all_by_ticker(db: AsyncSession, ticker: str) -> list[PriceTick] :
    return await get_prices_by_time(db, ticker)


async def get_last_price(db: AsyncSession, ticker: str) -> PriceTick | None:
    query: Select = (
        select(PriceTick)
        .where(PriceTick.ticker == ticker)
        .order_by(PriceTick.created_at.desc())
        .limit(1)
    )
    result = await db.execute(query)
    price: PriceTick | None = result.scalar_one_or_none()
    return price


async def get_prices_by_time(
    db: AsyncSession, ticker: str, time_from: Optional[int] = None, time_to: Optional[int] = None
) -> list[PriceTick] :
    query: Select = select(PriceTick).where(PriceTick.ticker == ticker)

    if time_from is not None:
        query = query.where(PriceTick.created_at >= time_from)

    if time_to is not None:
        query = query.where(PriceTick.created_at <= time_to)

    query = query.order_by(PriceTick.created_at.asc())

    result = await db.execute(query)

    prices: list[PriceTick] = result.scalars().all()
    return prices
