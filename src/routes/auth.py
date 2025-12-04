from fastapi import APIRouter,Depends
from src.schemas.userSchema import loginUser
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.database import get_db

authRouter = APIRouter(tags=["Auth"])


@authRouter.post("/login")
async def login_user(login_data : loginUser, db : AsyncSession = Depends(get_db)):
    

    pass