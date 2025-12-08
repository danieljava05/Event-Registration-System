from fastapi import APIRouter,Depends,status
from typing import List
from src.schemas.eventSchema import eventResponse,eventCreate,updateEvent
from src.db.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from src.services import eventServ

service = eventServ.EventService()
eventRouter = APIRouter(
    tags=["Event"]
)



@eventRouter.get("/", response_model=List[eventResponse], status_code= status.HTTP_200_OK)
async def get_all_event(db:AsyncSession = Depends(get_db)):
    return await service.get_all(db)

@eventRouter.get("/{id}",response_model=eventResponse, status_code= status.HTTP_200_OK)
async def get_event_by_id(id: int , db: AsyncSession = Depends(get_db)):
    return await service.get_event_by_id(id,db)

@eventRouter.get("/by-title/{title}",response_model=eventResponse, status_code= status.HTTP_200_OK)
async def get_event_by_title(title : str , db: AsyncSession = Depends(get_db)):
    return await service.get_event_by_title(title, db)

@eventRouter.post("/createEvent",response_model=eventResponse , status_code= status.HTTP_200_OK)
async def create_event(newEvent :eventCreate , db : AsyncSession = Depends(get_db)):
    return await service.create_event(newEvent , db)

@eventRouter.put("/update/{id}",response_model= eventResponse, status_code = status.HTTP_200_OK)
async def update_event(id: int , newUpdate :updateEvent, db : AsyncSession = Depends(get_db)):
    return await service.update_event(id,newUpdate,db)

@eventRouter.delete("/delete/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(id:int , db : AsyncSession = Depends(get_db)):
    return await service.delete_event(id, db)