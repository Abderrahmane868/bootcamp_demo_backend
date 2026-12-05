from fastapi import APIRouter, Depends, status, Response
from controllers import users_controllers
from schemas.users import UserLogin, UserResponse, UserSignup
from config.db import get_db
from dependencies.validation import check_username_existance
from dependencies.auth import check_auth
from models.users import User
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()


@router.post(
    "/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
async def signup(
    user: UserSignup,
    response: Response,
    _=Depends(check_username_existance),
    db=Depends(get_db),
):
    return await users_controllers.signup(user, _, response, db)


@router.post("/login", response_model=UserResponse)
async def login(
    user: UserLogin,
    response: Response,
    db: AsyncSession = Depends(get_db),
):
    return await users_controllers.login(user, response, db)


@router.post("/logout")
def logout(response: Response):
    return users_controllers.logout(response)


@router.get("/me", response_model=UserResponse)
def get_me(user: User = Depends(check_auth)):
    return users_controllers.get_me(user)
