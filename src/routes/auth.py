from fastapi import APIRouter,Depends
from src.schemas.userSchema import loginUser
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.database import get_db
from src.services import authServ
from typing import Annotated
from src.dependencies.security import RefreshTokenBearer


authRouter = APIRouter(tags=["Auth"])
auth = authServ.authService()


@authRouter.post("/login")
async def login_user(login_data : loginUser, db : AsyncSession = Depends(get_db)):
    return await auth.login_user(login_data,db)

@authRouter.get("/refresh_token")
async def get_access_token(token_details :Annotated[dict, Depends(RefreshTokenBearer())]):
    return await auth.get_access_token(token_details)
