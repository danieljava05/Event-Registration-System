from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from src.config import Config

database_url = Config.DATABASE_URL


engine = create_async_engine(
      url=database_url,
      echo=True
) 

sessionLocal =  sessionmaker(bind=engine,expire_on_commit=False, class_=AsyncSession)

class Base(DeclarativeBase):
   pass

async def init_db() -> None:
   async with engine.begin() as conn:
      await conn.run_sync(Base.metadata.create_all)

async def get_db():
   async with sessionLocal() as session:
      try:
         yield session
      finally :
         await session.close() 

