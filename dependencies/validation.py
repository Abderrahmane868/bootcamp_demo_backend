from config.db import get_db
from schemas.users import UserSignup
from fastapi import Depends, HTTPException, status
from sqlalchemy import select, func
from models.users import User
from sqlalchemy.ext.asyncio import AsyncSession


async def check_username_existance(
    user: UserSignup, db: AsyncSession = Depends(get_db)
):
    exists_user = await db.execute(
        select(User).where(user.username.lower() == func.lower(User.username))
    )
    exists_user = exists_user.scalars().first()
    if exists_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this username already exists",
        )

