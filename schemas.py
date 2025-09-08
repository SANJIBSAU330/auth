from pydantic import BaseModel, EmailStr
from sqlmodel import SQLModel,Field



class UserModel(SQLModel,table=True):

    id:int|None=Field( default=None, primary_key=True)
    username:str=Field( unique=True)
    full_name:str
    email:EmailStr
    hashed_password:str
    disabled :bool=Field(default=False)

class UserIN(BaseModel):
    username: str
    full_name: str
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None

class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None

class UserInDB(UserModel):
    hashed_password: str
