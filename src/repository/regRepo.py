from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import asc, func, select
from fastapi import HTTPException, status
from src.models.Model import Registration as Reg


class RegRepo:

    async def save(self, db: AsyncSession, regobj: Reg):
        db.add(regobj)
        await db.commit()
        await db.refresh(regobj)
        return regobj

    async def get_by_id(self, id: int, db: AsyncSession):
        query = await db.execute(select(Reg).where(Reg.id == id))
        return query.scalar_one_or_none()

    async def get_by_user_id(self, user_id: int, db: AsyncSession):
        query = await db.execute(select(Reg).where(Reg.user_id == user_id))
        return query.scalar_one_or_none()

    async def get_all_reg(self, db: AsyncSession):
        result = await db.execute(select(Reg).order_by(asc(Reg.id)))
        return result.scalars().all()

    async def get_by_user_and_event(self, user_id: int, event_id: int, db: AsyncSession):
        query = select(Reg).where(
            Reg.user_id == user_id,
            Reg.event_id == event_id
        )
        result = await db.execute(query)
        return result.scalar_one_or_none()

    async def count_event_registrations(self, event_id: int, db: AsyncSession):
        query = select(func.count(Reg.id)).where(
            Reg.event_id == event_id,
            Reg.status == "registered"
        )
        result = await db.execute(query)
        return result.scalar_one()

    async def get_user_registrations(self, user_id: int, db: AsyncSession):
        query = select(Reg).where(Reg.user_id == user_id).order_by(Reg.created_at.desc())
        result = await db.execute(query)
        return result.scalars().all()
