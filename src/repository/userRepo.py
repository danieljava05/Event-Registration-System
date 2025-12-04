from sqlalchemy import select,asc,func
from src.models.Model import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from fastapi.responses import JSONResponse





class UserRepo:
    async def get_all_users(self,db : AsyncSession):
        query = await db.execute(select(User).order_by(asc(User.id))
                                .options(selectinload(User.reg)))
        return query.scalars().all()
    
    async def get_user_by_id(self, user_id: int, db: AsyncSession):
        query = await db.execute(select(User).where(User.id == user_id)
                                .options(selectinload(User.reg)))
        return query.scalar_one_or_none()
    
    async def get_user_by_email(self, email : str , db : AsyncSession):
        query = await db.execute(
            select(User).where(User.email == email)
            .options(selectinload(User.reg)))
        return query.scalar_one_or_none()
    
    async def count_email_occurency(self, email : str , db: AsyncSession):
        count = await db.execute(
            select(func.count(User.email)).where(
                User.email == email
            )
        )
        return count.scalar_one()
        
    async def save_user(self, newUser : User, db: AsyncSession):
        db.add(newUser)
        await db.commit()
        await db.refresh(newUser)
        return newUser
    
    async def delete_user(self, del_user : User, db: AsyncSession):
        db.delete(del_user)
        await db.commit()
        return JSONResponse(
            content={
                "message" : "Deleted Successfully"
            }
        )

