from fastapi import APIRouter
from src.services import userServ
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends,status
from src.db.database import get_db
from src.schemas.userSchema import userResponse,createUser,updateUser
from typing import List
from src.dependencies.security import AccessTokenBearer

access_token_bearer = AccessTokenBearer()
userService = userServ.UserService()
userRouter = APIRouter(tags=["User"])

@userRouter.get("/", response_model=List[userResponse], status_code=status.HTTP_200_OK)
async def get_all(db: AsyncSession = Depends(get_db),
                user_details= Depends(access_token_bearer)):
    print(user_details["user"]["email"])
    return await userService.get_all_user(db)

@userRouter.get("/{id}",response_model=userResponse, status_code=status.HTTP_200_OK)
async def get_user_by_id(id : int, db : AsyncSession = Depends(get_db)):
    return await userService.get_user_id(id,db)

@userRouter.get("/by-email/{email}",response_model=userResponse, status_code=status.HTTP_200_OK)
async def get_user_by_email(email : str , db: AsyncSession = Depends(get_db)):
    return await userService.get_user_by_email(email,db)

@userRouter.post("/signup",response_model=userResponse, status_code=status.HTTP_201_CREATED)
async def create_User(newUser : createUser, db: AsyncSession = Depends(get_db)):
    return await userService.create_user(newUser,db)

@userRouter.put("/updateUser/{id}",response_model=userResponse, status_code=status.HTTP_202_ACCEPTED)
async def update_User(id : int,updateUser : updateUser, db : AsyncSession = Depends(get_db)):
    return await userService.update_user(id,updateUser,db)
    
@userRouter.delete("/deleteUser/{id}")
async def delete_User(id : int , db : AsyncSession = Depends(get_db)):
    return await userService.delete_user(id,db)