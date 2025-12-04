from src.services import userServ
from src.schemas.userSchema import loginUser
from sqlalchemy.ext.asyncio import AsyncSession


class authService:

    def __init__(self):
        self.serv = userServ.UserService()
    
    async def login_user(self,login_data : loginUser, db : AsyncSession):
        exist = await self.serv.get_user_by_email(login_data.email, db)
        if exist is not None:
            pass