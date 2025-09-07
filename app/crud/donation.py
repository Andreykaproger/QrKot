from typing import Sequence
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas.donation import DonationCreate, DonationUpdate
from app.models import Donation, User
from app.crud.base import CRUDBase


class DonationCRUD(CRUDBase[Donation, DonationCreate, DonationUpdate]):

    async def get_donation_by_user_id(
            self,
            user_id: int,
            session: AsyncSession,
    ) -> Sequence[Donation]:
        donation = await session.execute(
            select(Donation).where(
                user_id == Donation.user_id)
        )
        donation = donation.scalars().all()

        return donation

    async def get_donations_not_fully_invested(
            self,
            session: AsyncSession,
    ) -> Sequence[Donation]:
        donations = await session.execute(select(Donation).where(
            Donation.fully_invested == False).order_by(Donation.create_date)
        )
        donations = donations.scalars().all()

        return donations

donation_crud = DonationCRUD(Donation)


