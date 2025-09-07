from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession


from app.core.db import get_async_session
from app.schemas.charity_project import CharityProjectDB, CharityProjectCreate, CharityProjectUpdate
from app.crud.charity_project import charity_project_crud
from app.api.validators import validators
from app.core.user import current_user, current_superuser
from app.services.investments import investments

router = APIRouter()



@router.get(
    '/',
    response_model=list[CharityProjectDB],
)
async def get_all_charity_projects(
        session: AsyncSession = Depends(get_async_session)
):
    all_charity_projects = await charity_project_crud.get_multi(session)
    return all_charity_projects


@router.post(
    '/',
    response_model=CharityProjectDB,
    dependencies=[Depends(current_superuser)],
)
async def create_charity_project(
        charity_project: CharityProjectCreate,
        session: AsyncSession = Depends(get_async_session),
):
    """Только для суперюзеров."""
    await validators.check_project_name_duplicates(charity_project.name, session)
    new_charity_project = await charity_project_crud.create(charity_project, session)
    await investments.invest_to_projects(session)
    await session.refresh(new_charity_project)
    return new_charity_project

@router.patch(
    '/{project_id}',
    response_model= CharityProjectDB,
    dependencies=[Depends(current_superuser)],
)
async def update_charity_project(
        obj_in: CharityProjectUpdate,
        project_id: int,
        session: AsyncSession = Depends(get_async_session)
):
    """Только для суперюзеров."""
    charity_project = await validators.check_charity_project_exists(project_id,session)
    await validators.validate_update_closet_project(charity_project)
    if obj_in.full_amount is not None:
        await validators.validate_upgrade_amount(obj_in, charity_project)
        charity_project = await investments.update_updatable_project(charity_project)
    charity_project = await charity_project_crud.update(charity_project, obj_in, session)

    return charity_project

@router.delete(
    '/{project_id}',
    response_model=CharityProjectDB,
    dependencies=[Depends(current_superuser)]
)
async def delete_charity_project(
        project_id: int,
        session: AsyncSession = Depends(get_async_session)
):
    """Только для суперюзеров."""
    charity_project = await validators.check_charity_project_exists(project_id, session)
    if charity_project.invested_amount > 0:
        charity_project = charity_project_crud.close_charity_project(charity_project, session)
    else:
        charity_project = await charity_project_crud.remove(charity_project, session)

    return charity_project




