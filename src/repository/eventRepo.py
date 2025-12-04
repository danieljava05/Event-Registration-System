from sqlalchemy.ext.asyncio import AsyncSession
from src.models.Model import event
from sqlalchemy import select,asc
from sqlalchemy.orm  import selectinload


class eventrep():


    async def save(self,db : AsyncSession , eventObj : event ):
        db.add(eventObj)
        await db.commit()
        await db.refresh(eventObj)
        return eventObj

    async def get_event_by_id(self, event_id: int, db: AsyncSession):
        query = await db.execute(
            select(event)
            .options(selectinload(event.registrations))
            .where(event.id == event_id)
        )
        return query.scalar_one_or_none()
    
    async def get_event_by_title(self,title : str, db:AsyncSession):
        query=  await db.execute(select(event)
                                .options(selectinload(event.registrations))
                                .where(event.title == title))
        result = query.scalar_one_or_none()
        return result
    
    async def get_all_event(self, db: AsyncSession):
        query = await db.execute(
            select(event)
            .options(selectinload(event.registrations))
        )
        return query.scalars().all()