from schemas.users import UserSignup, UserLogin
from fastapi import HTTPException, status, Response
from sqlalchemy import select, func
from models.users import User
from sqlalchemy.ext.asyncio import AsyncSession
from config.hash import hash, verify_hash
import jwt
from config.settings import settings
from datetime import datetime, UTC, timedelta


async def signup(user: UserSignup, _: None, response: Response, db: AsyncSession):
    new_user = User(username=user.username, password=hash(user.password))
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    token_info = {
        "sub": str(new_user.id),
        "exp": datetime.now(UTC) + timedelta(minutes=settings.session_age),
    }
    token = jwt.encode(
        payload=token_info,
        algorithm=settings.algorithm,
        key=settings.secret_key.get_secret_value(),
    )
    response.set_cookie(
        key="token",
        samesite="none" if settings.environment == "prod" else "lax",
        expires=datetime.now(UTC) + timedelta(minutes=settings.session_age),
        httponly=True,
        secure=True if settings.environment == "prod" else False,
        value=token,
    )
    return new_user


async def login(user: UserLogin, response: Response, db: AsyncSession):
    db_user = await db.execute(
        select(User).where(func.lower(User.username) == user.username.lower())
    )
    db_user = db_user.scalars().first()
    unfound = False
    if not db_user:
        unfound = True
    if (not unfound) and (not verify_hash(user.password, db_user.password)):
        unfound = True
    if unfound:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="wrong credentials"
        )

    token_info = {
        "sub": str(db_user.id),
        "exp": datetime.now(UTC) + timedelta(minutes=settings.session_age),
    }
    token = jwt.encode(
        payload=token_info,
        algorithm=settings.algorithm,
        key=settings.secret_key.get_secret_value(),
    )
    response.set_cookie(
        key="token",
        samesite="none" if settings.environment == "prod" else "lax",
        expires=datetime.now(UTC) + timedelta(minutes=settings.session_age),
        httponly=True,
        secure=True if settings.environment == "prod" else False,
        value=token,
    )
    return db_user


def logout(response: Response):
    response.delete_cookie("token")


def get_me(user: User):
    return user
