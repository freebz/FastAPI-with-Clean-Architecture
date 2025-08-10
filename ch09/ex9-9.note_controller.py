# 코드 9.9 note/interface/controllers/note_controller.py

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/notes")

class NoteResponse(BaseModel):
    pass