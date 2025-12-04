from pydantic import BaseModel,Field
from src.models.Model import Role
from typing import Optional,List
from datetime import datetime
from src.schemas.regSchema import regResponse

class userInfo(BaseModel):
    name : str = Field(min_length=2, max_length=20)
    email : str = Field(max_length=40)
    password : str = Field(min_length=8, max_length=20)
    role : Optional[Role] = Role.user

class createUser(userInfo):
    pass

class userResponse(BaseModel):
    id: int
    name:str
    email:str
    role : Role
    created_at : datetime
    reg : List[regResponse] = []

class updateUser(BaseModel):
    name : Optional[str] = None
    email : Optional[str] = None
    role : Optional[Role] = Role.user

class loginUser(BaseModel):
    email : str = Field(max_length=40)
    password : str