from datetime import datetime

from sqlalchemy import BigInteger, Integer
from sqlalchemy import Text, String
from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import func

from p2f_api.apilogs import logger, fa
from .p2f_decbase import baseSQL

class p2f_api_metadata(baseSQL):
    __tablename__ = "p2f_api_metadata"
    pk_api_metadata: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    api_key: Mapped[str] = mapped_column(String(127), nullable=False, unique=True)
    api_value: Mapped[str] = mapped_column(Text, nullable=True)
    creation_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now()
    )
    update_timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now()
    )

###### Example usage

# HASHORAMA_COUNT           2000
# RECORD_HASH_ALGORITHM     MD5
# ALEMBIC_REVISION          1234567890abcd
# API VERSION               v1.2.3
