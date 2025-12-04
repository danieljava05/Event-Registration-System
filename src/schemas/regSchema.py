from typing import Optional
from pydantic import BaseModel,Field
from datetime import datetime
from src.models.Model import StatusEnum

class regInfo(BaseModel):
    event_id : int
class regCreate(regInfo):
    pass

class regResponse(BaseModel):
    id : int
    event_id : int
    user_id :int
    status : Optional[StatusEnum] = StatusEnum.not_registered
    created_at : datetime

    class Config:
        from_attributes=  True

class StatusUpdatePayload(BaseModel):
    status: StatusEnum