from src.repository.userRepo import UserRepo
from sqlalchemy.ext.asyncio import AsyncSession
from src.schemas.userSchema import createUser,updateUser
from fastapi.exceptions import HTTPException
from fastapi import status
from src.utils.hashing import hash
from src.models.Model import User


class UserService:

    def __init__(self):
        self.repo =  UserRepo()
    
    async def get_all_user(self, db: AsyncSession):
        users = await self.repo.get_all_users(db)
        if not users:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No user found"
            )
        return users

    async def get_user_id(self,id : int, db: AsyncSession):
        user = await self.repo.get_user_by_id(id,db)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {id} not found"
            )
        return user
    
    async def get_user_by_email(self, email: str , db : AsyncSession):
        user = await self.repo.get_user_by_email(email,db)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with email {email} doesn't exists"
            )
        return user

    async def create_user(self, newUser : createUser, db : AsyncSession):
        check_email = await self.repo.count_email_occurency(newUser.email,db)
        if check_email >= 3:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail = "Use another email to signup"
            )
        hashed_password= hash.hash_pwd(newUser.password)
        newUser.password = hashed_password
        userModel = User(
            name= newUser.name,
            email= newUser.email,
            hash_password = newUser.password,
            role= newUser.role
        )
        
        
        saved_user = await self.repo.save_user(userModel,db)
        get_user = await self.repo.get_user_by_id(saved_user.id, db)
        return get_user
    
    async def update_user(self, id: int, updateUser : updateUser, db: AsyncSession):
        exist = await self.repo.get_user_by_id(id,db)
        if not exist:
            raise HTTPException(
                status_code= status.HTTP_404_NOT_FOUND,
                detai ="User not found"
            )
        
        user = updateUser.model_dump(exclude_unset=True)
        for k,v in user.items():
            setattr(exist,k,v)
        
        await db.commit()
        await db.refresh(exist)

        return exist

    async def delete_user(self, id : int, db : AsyncSession):
        exist = await self.repo.get_user_by_id(id,db)
        if not exist:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail= "User not found"
            )
        return await self.repo.delete_user(exist,db)
        
