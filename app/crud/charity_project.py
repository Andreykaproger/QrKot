from typing import Optional, Sequence

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime

from app.crud.base import CRUDBase
from app.schemas.charity_project import CharityProjectCreate, CharityProjectUpdate
from app.models import CharityProject



class CRUDCharityProject(CRUDBase[
    CharityProject,
    CharityProjectCreate,
    CharityProjectUpdate,
]):

    async def get_charity_project_id_by_name(
            self,
            name: str,
            session: AsyncSession,
    ) -> Optional[int]:
        charity_project = await session.execute(select(CharityProject.id).where(
            name.lower() == func.lower(CharityProject.name)
            )
        )
        charity_project = charity_project.scalars().first()

        return charity_project

    async def get_charity_projects_not_fully_invested_sorted(
            self,
            session: AsyncSession,
    ) -> Sequence[CharityProject]:
        charity_projects = await session.execute(select(CharityProject).where(
            CharityProject.fully_invested == False
            ).order_by(
                CharityProject.create_date)
            )
        charity_projects = charity_projects.scalars().all()

        return charity_projects

    async def close_charity_project(
            self,
            db_obj: CharityProject,
            session: AsyncSession
    ) -> CharityProject:
        db_obj.fully_invested = True
        db_obj.close_date = datetime.now()
        session.add(db_obj)
        await session.commit()
        await session.refresh(db_obj)

        return db_obj

charity_project_crud = CRUDCharityProject(CharityProject)


