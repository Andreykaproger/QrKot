from sqlalchemy import Column, String, Text

from app.core.db import Base
from app.models.base import GeneralModel


class CharityProject(Base, GeneralModel):
    name = Column(String(100),nullable=False, unique=True)
    description = Column(Text(100), nullable=False)

