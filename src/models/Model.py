from datetime import datetime
import enum
from typing import List, Optional
from src.db.database import Base
from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy.orm import relationship
from sqlalchemy import ForeignKey, Integer,String,func,DateTime,Text, Enum,Date

class StatusEnum(str, enum.Enum):
    registered = "registered"
    cancelled = "cancelled"
    not_registered = "not_registered"

class Role(str, enum.Enum):
    user ="user"
    admin = "admin"

class event(Base):
    __tablename__="event"

    id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, index=True)
    title :Mapped[str] = mapped_column(String(255), nullable= False)
    description : Mapped[str] = mapped_column(Text)
    start_time : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    end_time :Mapped[datetime] = mapped_column(DateTime, nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    location : Mapped[str] = mapped_column(String(255), nullable=True)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    registrations: Mapped[List["Registration"]] = relationship(back_populates="event")

class Registration(Base):
    __tablename__="registration"


    id : Mapped[int] = mapped_column(Integer, index=True, primary_key=True, autoincrement=True)
    event_id : Mapped[int]  = mapped_column(Integer, ForeignKey("event.id"), nullable=False)
    user_id : Mapped[int] = mapped_column(Integer, ForeignKey("user.id"), nullable=False)
    status: Mapped[StatusEnum] = mapped_column(Enum(StatusEnum), default=StatusEnum.not_registered)
    created_at :Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    cancelled_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True)

    event : Mapped["event"] = relationship( back_populates="registrations")
    user : Mapped["User"] = relationship(back_populates="reg")

class User(Base):

    __tablename__="user"
    id : Mapped[int] = mapped_column(Integer,primary_key=True,  autoincrement=True, index=True)
    name : Mapped[str] = mapped_column(String(255),nullable=False,index=True)
    email : Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    hash_password : Mapped[str] = mapped_column(String(255),nullable=False)
    role  : Mapped[Role] = mapped_column(Enum(Role), default= Role.user,index=True)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default= func.now())
    updated_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), onupdate=func.now(), nullable = True)

    reg: Mapped[List["Registration"]] = relationship(back_populates="user")
