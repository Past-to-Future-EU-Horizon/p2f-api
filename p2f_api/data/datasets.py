# Batteries included libraries
from datetime import date
from datetime import datetime
from zoneinfo import ZoneInfo
from uuid import UUID

# Third Party Libraries
from sqlalchemy import BigInteger
from sqlalchemy import Text
from sqlalchemy import Date
from sqlalchemy import JSON
from sqlalchemy import Boolean
from sqlalchemy import Uuid
from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import func

# Local libraries
from p2f_api.apilogs import logger, fa
from .p2f_decbase import baseSQL
from .db_connection import engine

logger.debug(f"{fa.data} {__name__}")


class datasets(baseSQL):
    __tablename__ = "p2f_datasets"
    pk_datasets: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    dataset_id: Mapped[UUID] = mapped_column(
        Uuid, unique=True, nullable=False, default=func.gen_random_uuid()
    )
    parent_dataset_id: Mapped[UUID] = mapped_column(Uuid, nullable=True, default=None)
    doi: Mapped[str] = mapped_column(Text, index=True, unique=False)
    url: Mapped[str] = mapped_column(Text, nullable=True)
    title: Mapped[str] = mapped_column(Text, index=True)
    sub_dataset_name: Mapped[str] = mapped_column(Text, nullable=True)
    publication_date: Mapped[date] = mapped_column(Date)
    is_new_p2f: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    is_sub_dataset: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    creation_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now()
    )
    update_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )

baseSQL.metadata.create_all(engine)