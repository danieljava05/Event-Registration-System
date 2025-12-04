from typing import Optional,List
from pydantic import BaseModel, Field
from datetime import datetime

from src.schemas.regSchema import regResponse


class eventInfo(BaseModel):
    title:str
    description : str
    start_time : Optional[datetime] = None
    end_time : Optional[datetime] = None
    capacity : int
    location : str
    

class eventCreate(eventInfo):
    pass

class eventResponse(BaseModel):
    title:str
    description : str
    start_time : datetime
    end_time : datetime
    capacity : int
    location : str
    registrations: List[regResponse] = []


    class Config:
        from_attributes =True

class updateEvent(BaseModel):
    title:Optional[str] = None
    description : Optional[str] = None
    start_time : Optional[datetime] = None
    end_time : Optional[datetime] = None
    capacity : Optional[int] = None
    location : Optional[str] = None
    