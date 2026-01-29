from uuid import uuid4

from sqlalchemy import UUID, Column, Float, String

from app.models import Base, TimeStampableModel


class PriceTick(Base, TimeStampableModel):
    __tablename__ = "currecies"

    id = Column(UUID, default=uuid4, unique=True, nullable=False, primary_key=True)

    ticker = Column(String())
    price = Column(Float())
