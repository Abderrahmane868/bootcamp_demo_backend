from pydantic import Field, BaseModel


class UserSignup(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=8, max_length=50)


class UserLogin(UserSignup):
    pass


class UserResponse(BaseModel):
    id: int
    username : str
