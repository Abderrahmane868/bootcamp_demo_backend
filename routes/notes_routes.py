from fastapi import APIRouter, Depends, Response, status

from config.db import get_db
from controllers import notes_controllers
from dependencies.auth import check_auth
from models.users import User
from schemas.notes import CreateNote, NoteResponse, NoteUpdate
from sqlalchemy.ext.asyncio import AsyncSession


router = APIRouter()


@router.post("/", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
async def create_note(
    note: CreateNote,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(check_auth),
):
    return await notes_controllers.create_note(note, db, user)


@router.get("/", response_model=list[NoteResponse])
async def get_all_notes(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(check_auth),
):
    return await notes_controllers.get_all_notes(db, user)


@router.get("/filter", response_model=list[NoteResponse])
async def filter_notes(
    term: str,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(check_auth),
):
    return await notes_controllers.filter_notes(term, db, user)


@router.get("/{id}", response_model=NoteResponse)
async def get_note_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(check_auth),
):
    return await notes_controllers.get_note_by_id(id, db, user)


@router.patch("/{id}", response_model=NoteResponse)
async def modify_note(
    id: int,
    updated_note: NoteUpdate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(check_auth),
):
    return await notes_controllers.modify_note(updated_note, id, db, user)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note_by_id(
    id: int,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(check_auth),
):
    return await notes_controllers.delete_note_by_id(id, db, user)


@router.delete("/", status_code=status.HTTP_204_NO_CONTENT)
async def delete_all_notes(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(check_auth),
):
    return await notes_controllers.delete_all_notes(db, user)
