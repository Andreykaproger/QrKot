from pydantic import BaseModel, Field, Extra
from datetime import datetime
from typing import Optional


class DonationBase(BaseModel):
    full_amount: int = Field(gt=0)
    comment: Optional[str] = None

    class Config:
        extra = Extra.forbid

class DonationCreate(DonationBase):
    pass


class DonationUpdate(DonationBase):
    pass


class DonationDB(DonationBase):
    id: int
    create_date: datetime

    class Config:
        orm_mode = True

class ReadAllDonations(DonationDB):
    user_id: int
    invested_amount: int
    fully_invested: bool = False
    close_date: Optional[datetime]