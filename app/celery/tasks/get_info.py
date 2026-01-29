import aiohttp
from celery import shared_task

from app.database import AsyncSessionFactory
from app.schemas.price.price import PriceTickCreate
from app.services.price.price import PriceService


@shared_task
def get_data():
    import asyncio

    loop = asyncio.get_event_loop()
    if loop.is_closed():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
    loop.run_until_complete(_get_data())


async def _get_data():
    for ticker in ["btc_usd", "eth_usd"]:
        price = await fetch_price(ticker)
        tick = PriceTickCreate(ticker=ticker, price=price)
        async with AsyncSessionFactory() as session:
            price_service = PriceService(session)
            await price_service.create(tick)


async def fetch_price(ticker: str):
    url = f"https://www.deribit.com/api/v2/public/get_index_price?index_name={ticker}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            data = await resp.json()
            return data["result"]["index_price"]
