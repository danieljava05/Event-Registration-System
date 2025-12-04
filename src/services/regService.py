from sqlalchemy import func
from src.repository.regRepo import RegRepo
from src.repository.userRepo import UserRepo
from src.repository.eventRepo import eventrep
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.exceptions import HTTPException
from fastapi import status
from src.schemas.regSchema import regCreate
from src.repository.eventRepo import eventrep
from src.models.Model import Registration as Reg, StatusEnum

class registration:

    def __init__(self):
        self.repo = RegRepo()
        self.user_repo = UserRepo()
        self.event_repo = eventrep()
    
    async def get_reg_by_id(self, id : int , db: AsyncSession):
        reg_data = await self.repo.get_by_id(id,db)

        if not reg_data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail= f"Registration with id {id} not found"
            )
        return reg_data
    
    async def create_reg(self, newReg: regCreate, user_id : int,  db: AsyncSession):
        event_data = await self.event_repo.get_event_by_id(newReg.event_id, db)
        if not event_data:
            raise HTTPException(status_code=404, detail="Event not found")

        user_data = await self.user_repo.get_user_by_id(user_id, db)
        if not user_data:
            raise HTTPException(status_code=404, detail="User not found")

        
        existing = await self.repo.get_by_user_and_event(
            user_id, newReg.event_id, db
        )
        if existing and existing.status == "registered":
            raise HTTPException(400, "User already registered")

        count = await self.repo.count_event_registrations(event_data.id, db)
        if count >= event_data.capacity:
            raise HTTPException(400, "Event capacity reached")

        
        reg_dict = newReg.model_dump()
        reg_dict["status"] = StatusEnum.registered
        reg_dict["user_id"] = user_id
        new_reg = Reg(**reg_dict)
        return await self.repo.save(db, new_reg)
    
    async def cancel_registration(self, reg_id: int, db: AsyncSession):

        reg_obj = await self.repo.get_by_id(reg_id, db)
        if not reg_obj:
            raise HTTPException(404, "Registration not found")

        if reg_obj.status == "cancelled":
            raise HTTPException(400, "Already cancelled")

        reg_obj.status = "cancelled"
        reg_obj.cancelled_at = func.now()

        db.add(reg_obj)
        await db.commit()
        await db.refresh(reg_obj)

        return {"message": "Registration cancelled", "id": reg_id}

    async def get_all_registrations(self, db: AsyncSession):
        result = await self.repo.get_all_reg(db)
        if not result:
            raise HTTPException(404, "No registrations found")
        return result
    
    async def get_registration_by_id(self, reg_id: int, db: AsyncSession):
        reg = await self.repo.get_by_id(reg_id, db)
        if not reg:
            raise HTTPException(404, f"Registration with id {reg_id} not found")
        return reg
    
    async def get_user_registrations(self, user_id: int, db: AsyncSession):
        user = await self.user_repo.get_user_by_id(user_id, db)
        if not user:
            raise HTTPException(404, "User not found")

        regs = await self.repo.get_user_registrations(user_id, db)
        return regs
    
    async def update_registration_status(
        self, reg_id: int, status_value: StatusEnum, db: AsyncSession
    ):

        reg = await self.repo.get_by_id(reg_id, db)
        if not reg:
            raise HTTPException(404, "Registration not found")

        if reg.status == status_value:
            raise HTTPException(400, "Status already set to this value")

        reg.status = status_value

        if status_value == StatusEnum.cancelled:
            reg.cancelled_at = func.now()

        db.add(reg)
        await db.commit()
        await db.refresh(reg)

        return reg
    
    async def delete_registration(self, reg_id: int, db: AsyncSession):

        reg = await self.repo.get_by_id(reg_id, db)
        if not reg:
            raise HTTPException(404, "Registration not found")

        await db.delete(reg)
        await db.commit()

        return {"message": "Registration deleted", "id": reg_id}
    

