from datetime import datetime
from sqlalchemy import Column, Integer, Boolean, DateTime




class GeneralModel:
    full_amount = Column(Integer, nullable=False)
    invested_amount = Column(Integer, default=0)
    fully_invested = Column(Boolean, default=False)
    create_date = Column(DateTime, nullable=False)
    close_date = Column(DateTime)


    async def full_invested(self):
        self.invested_amount = self.full_amount
        self.fully_invested = True
        self.close_date = datetime.now()