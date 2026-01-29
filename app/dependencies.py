from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from app.database import AsyncSessionFactory


async def async_get_db() -> AsyncGenerator[AsyncSession, Exception]:
    async with AsyncSessionFactory() as session:
        try:
            yield session
        except Exception as e:
            print(f"An error occurred: {e}")
            raise e
