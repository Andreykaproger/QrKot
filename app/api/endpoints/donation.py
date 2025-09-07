from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.donation import donation_crud
from app.schemas.donation import DonationCreate, DonationDB, ReadAllDonations
from app.core.db import get_async_session
from app.core.user import current_user, current_superuser
from app.models import User
from app.services.investments import investments


router = APIRouter()

@router.get(
    '/',
    response_model=list[ReadAllDonations],
    dependencies= [Depends(current_superuser),],
    description = "Получить список пожертвований",
)
async def get_all_donations(session: AsyncSession = Depends(get_async_session)):
    """Только для суперюзеров."""
    donations_list = await donation_crud.get_multi(session)
    return donations_list

@router.get(
    '/my',
    response_model=list[DonationDB],
    dependencies=[Depends(current_user)],
)
async def get_my_donations(
        user: User = Depends(current_user),
        session: AsyncSession = Depends(get_async_session)
):
    donation = await donation_crud.get_donation_by_user_id(user.id, session)
    return donation

@router.post(
    '/',
    response_model=DonationDB,
    dependencies=[Depends(current_user),]
)
async def create_new_donation(
        obj_in: DonationCreate,
        user: User = Depends(current_user),
        session: AsyncSession = Depends(get_async_session),
):
    new_donate = await donation_crud.create(obj_in,session, user)
    await investments.invest_to_projects(session)
    await session.refresh(new_donate)

    return new_donate


