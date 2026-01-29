from uuid import UUID

from fastapi import APIRouter, Body, Depends, Query

from app.constants.urls import Urls
from app.schemas.price.price import (
    PriceTickGet,
)
from app.schemas.responses.price import all_by_time_response, all_prices_response, get_last_response
from app.services.price.price import PriceService

price_router = APIRouter()


@price_router.get(
    Urls.get_all.value, response_model=list[PriceTickGet], responses=all_prices_response
)
async def get_all_prices(
    ticker: str = Query(..., description="Ticker of the currency"),
    price_service: PriceService = Depends(PriceService),
) -> list[PriceTickGet]:
    return await price_service.get_all(ticker)


@price_router.get(
    Urls.get_all_by_time.value, response_model=list[PriceTickGet], responses=all_by_time_response
)
async def get_all_prices_by_time(
    ticker: str = Query(..., description="Ticker of the currency"),
    time_from: int | None = Query(None, description="UNIX timestamp from"),
    time_to: int | None = Query(None, description="UNIX timestamp to"),
    price_service: PriceService = Depends(PriceService),
) -> list[PriceTickGet]:
    return await price_service.get_by_time(ticker, time_from, time_to)


@price_router.get(Urls.get_last.value, response_model=PriceTickGet, responses=get_last_response)
async def get_last_price(
    ticker: str = Query(..., description="Ticker of the currency"),
    price_service: PriceService = Depends(PriceService),
) -> PriceTickGet:
    return await price_service.get_last(ticker)
