from fastapi import FastAPI
from app.routers import auth, users, items, upload
from app.middleware.errors import error_handler
from sqlalchemy import create_engine
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.middleware("http")(error_handler)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(items.router)
app.include_router(upload.router)
