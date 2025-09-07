from sqlalchemy.ext.asyncio import AsyncSession

from app.models import CharityProject
from app.crud.charity_project import charity_project_crud
from app.crud.donation import donation_crud


class Investments:

    async def update_updatable_project(
            self,
            charity_project: CharityProject
    ) -> CharityProject:
        if charity_project.full_amount == charity_project.invested_amount:
            await charity_project.full_invested()

        return charity_project

    async def invest_to_projects(
            self,
            session: AsyncSession,
    ) -> None:
        all_projects = await charity_project_crud.get_charity_projects_not_fully_invested_sorted(session)
        all_donations = await donation_crud.get_donations_not_fully_invested(session)

        project = 0
        donate = 0
        while project < len(all_projects) and donate < len(all_donations):
            donate_ost = all_donations[donate].full_amount - all_donations[donate].invested_amount
            project_ost = all_projects[project].full_amount - all_projects[project].invested_amount
            if donate_ost < project_ost:
                all_projects[project].invested_amount += donate_ost
                await all_donations[donate].full_invested()
                donate += 1
            elif donate_ost > project_ost:
                all_donations[donate].invested_amount += project_ost
                await all_projects[project].full_invested()
                project += 1
            else:
                await all_donations[donate].full_invested()
                await all_projects[project].full_invested()
                project += 1
                donate += 1
        await session.commit()

investments = Investments()