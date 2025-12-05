from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.eventSchema import eventCreate, updateEvent
from src.repository.eventRepo import eventrep
from src.models import Model
from fastapi.responses import JSONResponse
from datetime import datetime


class EventService:

    def __init__(self):
        self.repo = eventrep()

    async def get_all(self, db: AsyncSession):
        results = await self.repo.get_all_event(db)

        if not results:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No events available"
            )

        return results

    async def get_event_by_id(self, event_id: int, db: AsyncSession):
        result = await self.repo.get_event_by_id(event_id, db)

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Event with ID {event_id} does not exist"
            )

        return result

    async def get_event_by_title(self, title: str, db: AsyncSession):
        result = await self.repo.get_event_by_title(title, db)

        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Event with title '{title}' does not exist"
            )

        return result

    async def create_event(self, event_obj: eventCreate, db: AsyncSession):
        
        checkTitle = await self.repo.get_event_by_title(event_obj.title,db)
        if checkTitle:
            raise HTTPException(
                status_code = status.HTTP_302_FOUND,
                detail= "Title already exists, IT must be unique"
            )
        data_dict = event_obj.model_dump()
        new_event = Model.event(**data_dict)
        await self.repo.save(db, new_event)
        get_recently_event = await self.get_event_by_id(new_event.id,db)
        return get_recently_event

    async def update_event(self, event_id: int, update_obj: updateEvent, db: AsyncSession):
        event_record = await self.repo.get_event_by_id(event_id, db)

        if not event_record:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Event with ID {event_id} does not exist"
            )

        update_data = update_obj.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(event_record, key, value)

        await db.commit()
        await db.refresh(event_record)

        return event_record

    async def delete_event(self, event_id: int, db: AsyncSession):
        event_record = await self.repo.get_event_by_id(event_id, db)

        if not event_record:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Event does not exist"
            )

        await db.delete(event_record)
        await db.commit()

        return {"message": "Event deleted successfully"}
