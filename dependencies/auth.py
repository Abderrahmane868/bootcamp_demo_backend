from sqlalchemy.ext.asyncio import AsyncSession
from config.db import get_db
from fastapi import Depends, Cookie, HTTPException, status, Request
import jwt
from config.settings import settings
from sqlalchemy import select
from models.users import User


async def check_auth(
    
    token: str | None = Cookie(default=None),
    db: AsyncSession = Depends(get_db),
):
    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized"
        )
    try:
        decoded_token = jwt.decode(
            token, settings.secret_key.get_secret_value(), settings.algorithm
        )
        try:
            id = int(decoded_token["sub"])
        except (KeyError, ValueError, TypeError):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid token"
            )
        user = await db.execute(select(User).where(User.id == id))
        user = user.scalars().first()
        if user is None:

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized"
            )

        return user
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="expired session"
        )
    except jwt.InvalidTokenError as e:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="unauthorized"
        )
