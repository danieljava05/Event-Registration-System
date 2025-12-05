from fastapi import FastAPI
from src.db.database import init_db
from contextlib import asynccontextmanager
from src.routes.event import eventRouter
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from src.routes.reg import router
from src.routes.user import userRouter
from src.routes.auth import authRouter


@asynccontextmanager
async def life_span(app:FastAPI):
    print("The application just started......")
    try:
        await init_db()
        print("✅ Database tables created")
    except Exception as e:
        print("Error occured : ",e)
    yield
    print("The application is ending now!!!")



version = "v1"
app = FastAPI(
    title="Event Registartion System",
    description="A detailed event registration system ",
    version=version,
    lifespan=life_span
)

app.include_router(eventRouter , prefix=f"/api/{version}/event")
app.include_router(router, prefix=f"/api/{version}/registration")
app.include_router(userRouter,prefix=f"/api/{version}/user")
app.include_router(authRouter,prefix=f"/api/{version}/auth")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


if __name__ ==  "__main__":
    uvicorn.run(
        app= "main:app",
        host= "localhost",
        port= 8000,
        reload =True
    )





