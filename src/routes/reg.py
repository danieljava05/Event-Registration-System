from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.database import get_db
from src.schemas.regSchema import regCreate, regResponse,StatusUpdatePayload
from src.models.Model import StatusEnum
from src.services.regService import registration

router = APIRouter(tags=["Registration"])
service = registration()


@router.post("/", response_model=regResponse, status_code=status.HTTP_201_CREATED)
async def create_registration(payload: regCreate, db: AsyncSession = Depends(get_db)):
    return await service.create_reg(payload,6, db)


@router.get("/", response_model=list[regResponse])
async def get_all_registrations(db: AsyncSession = Depends(get_db)):
    return await service.get_all_registrations(db)


@router.get("/{reg_id}", response_model=regResponse)
async def get_registration_by_id(reg_id: int, db: AsyncSession = Depends(get_db)):
    return await service.get_registration_by_id(reg_id, db)


@router.get("/user/{user_id}", response_model=list[regResponse])
async def get_user_registrations(user_id: int, db: AsyncSession = Depends(get_db)):
    return await service.get_user_registrations(user_id, db)

@router.put("/{reg_id}/status", response_model=regResponse)
async def update_registration_status(
    reg_id: int,
    payload: StatusUpdatePayload,
    db: AsyncSession = Depends(get_db),
):
    return await service.update_registration_status(reg_id, payload.status, db)


@router.post("/{reg_id}/cancel")
async def cancel_registration(reg_id: int, db: AsyncSession = Depends(get_db)):
    return await service.cancel_registration(reg_id, db)


@router.delete("/{reg_id}")
async def delete_registration(reg_id: int, db: AsyncSession = Depends(get_db)):
    return await service.delete_registration(reg_id, db)
