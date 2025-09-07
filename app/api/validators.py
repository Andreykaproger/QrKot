from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import CharityProject
from app.schemas.charity_project import CharityProjectUpdate
from app.crud.charity_project import charity_project_crud


class Validators:

    async def check_project_name_duplicates(
        self,
        name: str,
        session: AsyncSession
    ) -> None:
        charity_project = await charity_project_crud.get_charity_project_id_by_name(
            name,
            session,
        )
        if charity_project:
            raise HTTPException(
                status_code=422,
                detail="Благотворительный проект с таким именем уже существует!"
            )


    async def check_charity_project_exists(
            self,
            id: int,
            session: AsyncSession,
    ) -> CharityProject:
        charity_project = await charity_project_crud.get(id, session)
        if not charity_project:
            raise HTTPException(
                status_code=404,
                detail="Благотворительный проект не найден!"
            )
        return charity_project

    async def check_charity_project_investions(
            self,
            charity_project: CharityProject
    ) -> None:
        if charity_project.invested_amount > 0:
            raise HTTPException(
                status_code=422,
                detail="Нельзя удалить проект с вложенными инвестициями!",
            )

    async def validate_update_closet_project(
            self,
            charity_project: CharityProject,
    ) -> None:
        if charity_project.fully_invested == True:
            raise HTTPException(
                status_code=422,
                detail="Нельзя редактировать закрытый проект.",
            )

    async def validate_upgrade_amount(
            self,
            obj_in: CharityProjectUpdate,
            charity_project: CharityProject
    ) -> None:
        if obj_in.full_amount < charity_project.invested_amount:
            raise HTTPException(
                status_code=422,
                detail="Нельзя установить требуемую сумму меньше уже вложенной!"
            )



validators = Validators()
