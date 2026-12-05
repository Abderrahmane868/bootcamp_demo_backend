from schemas import notes
from fastapi import HTTPException, status, Response
from sqlalchemy import select, delete, func
from models.users import User
from models.notes import Note
from sqlalchemy.ext.asyncio import AsyncSession
from config.settings import settings
from datetime import datetime, UTC, timedelta


async def create_note(note: notes.CreateNote, db: AsyncSession, user: User):
    new_note = Note(title=note.title, description=note.description, owner_id=user.id)
    db.add(new_note)
    await db.commit()
    await db.refresh(new_note)
    return new_note


async def get_all_notes(db: AsyncSession, user: User):
    notes = await db.execute(select(Note).where(Note.owner_id == user.id))
    notes = notes.scalars().all()

    return notes


async def get_note_by_id(id: int, db: AsyncSession, user: User):
    note = await db.execute(select(Note).where(Note.owner_id == user.id, Note.id == id))
    note = note.scalars().first()

    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="no note with this id"
        )

    return note


async def modify_note(
    updated_note: notes.NoteUpdate, id: int, db: AsyncSession, user: User
):
    if (updated_note.description is None) and (updated_note.title is None):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="msut include a field to modify",
        )
    note = await db.execute(select(Note).where(Note.owner_id == user.id, Note.id == id))
    note = note.scalars().first()

    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="no note with this id"
        )

    if updated_note.title is not None:
        note.title = updated_note.title
    if updated_note.description is not None:
        note.description = updated_note.description
    await db.commit()
    await db.refresh(note)
    return note


async def delete_note_by_id(id: int, db: AsyncSession, user: User):
    note = await db.execute(select(Note).where(Note.owner_id == user.id, Note.id == id))
    note = note.scalars().first()

    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="no note with this id"
        )

    await db.delete(note)
    await db.commit()


async def delete_all_notes(db: AsyncSession, user: User):
    result = await db.execute(delete(Note).where(Note.owner_id == user.id))
    await db.commit()


async def filter_notes(term: str | None, db: AsyncSession, user: User):
    notes = await db.execute(
        select(Note).where(
            user.id == Note.owner_id, func.lower(Note.title).contains(term.lower())
        )
    )
    notes = notes.scalars().all()

    if notes == []:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="no result")
    return notes
