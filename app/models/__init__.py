from sqlalchemy.orm import declarative_base

Base = declarative_base()

from sqlalchemy import BigInteger, Column, text


class TimeStampableModel:
    created_at = Column(
        BigInteger, server_default=text("EXTRACT(EPOCH FROM NOW())::BIGINT"), nullable=False
    )
