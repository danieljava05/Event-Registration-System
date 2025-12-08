from src.services import userServ
from src.schemas.userSchema import loginUser
from sqlalchemy.ext.asyncio import AsyncSession
from src.utils.hashing import hash
from fastapi.exceptions import HTTPException
from fastapi import status 
from src.dependencies.userToken import create_access_token
from datetime import timedelta,datetime
from src.config import Config
from fastapi.responses import JSONResponse


class authService:

    def __init__(self):
        self.serv = userServ.UserService()
    
    async def login_user(self,login_data : loginUser, db : AsyncSession):
        user = await self.serv.get_user_by_email(login_data.email, db)
        if user is not None:
            check_pwd = hash.verify(login_data.password,user.hash_password)
            if check_pwd:
                access_token = create_access_token(
                    userData ={
                        "email" : user.email,
                        "id" : user.id
                    }
                )
                refresh_token = create_access_token(
                    userData ={
                        "email" : user.email,
                        "id" : user.id
                    },
                    expiry = timedelta(days=Config.REFRESH_EXPIRY_SECONDS),
                    refresh = True
                )

                return JSONResponse(
                    content={
                        "message" : "Login successfully",
                        "access_token" : access_token,
                        "refresh_token" : refresh_token,
                        "user" : {
                            "email ": user.email,
                            "id" : user.id
                        }
                    }
                )
            raise HTTPException(
                    status_code= status.HTTP_403_FORBIDDEN,
                    detail= "Invalid email or password"
                )
        
    async def get_access_token(self,token_details : dict):
        expiry_timestamp = token_details["exp"]

        if datetime.fromtimestamp(expiry_timestamp) > datetime.now():
                new_access_token = create_access_token(
                    userData= token_details["user"]
                )
                return JSONResponse(
                    content={
                        "access_token" : new_access_token
                    }
                )
        raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail= "Invalid or expired refresh token"
        )