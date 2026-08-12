from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from app.api.v1.router import api_router 
from app.models.tarea import Tarea
from app.database import create_db_and_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(
    title="To-Do List API", 
    lifespan=lifespan,
    description="API para la gestión de tareas con FastAPI, SQLModel y Pytest",
    version="1.0.0"
    )

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def read_root():
    return {"message": "Welcome to the To-Do List API!"}