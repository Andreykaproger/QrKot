from pydantic import BaseModel, Field, Extra
from typing import Optional
from datetime import datetime


class CharityProjectBase(BaseModel):
    name: Optional[str] = Field(None,min_length=1, max_length=100)
    description: Optional[str] = Field(None)
    full_amount: Optional[int] = Field(None, gt=0)

    class Config:
        extra = Extra.forbid

class CharityProjectCreate(CharityProjectBase):
    name: str = Field(min_length=1, max_length=100)
    description: str
    full_amount: int = Field(gt=0)

class CharityProjectUpdate(CharityProjectBase):
    pass

class CharityProjectDB(CharityProjectCreate):
    id: int
    invested_amount: int
    fully_invested: bool
    create_date: datetime
    close_date: Optional[datetime]

