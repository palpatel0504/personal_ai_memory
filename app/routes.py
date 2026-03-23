from fastapi import APIRouter
from fastapi.responses import FileResponse
from pydantic import BaseModel
from app.memory import store_memory, retrieve_memory, ask_memory
from app.memory_layers import get_working_memory

router = APIRouter(tags=["Memory Engine"])


class MemoryInput(BaseModel):
    text: str


@router.get("/")
def home():
    return FileResponse("static/index.html")


@router.post("/add")
def add_memory(data: MemoryInput):
    return store_memory(data.text)


@router.get("/search")
def search_memory(query: str):
    try:
        return retrieve_memory(query)
    except Exception as e:
        return {"error": str(e)}


@router.get("/ask")
def ask(query: str):
    try:
        return ask_memory(query)
    except Exception as e:
        return {"error": str(e)}


@router.get("/working-memory")
def working():
    return {"working_memory": get_working_memory()}