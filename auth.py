from fastapi import Depends,HTTPException, status
from fastapi.security import OAuth2PasswordBearer,HTTPBearer
from jwt.exceptions import InvalidTokenError
from sqlalchemy.orm import Session
from database import get_db
from schemas import *
import jwt
from security import *
security=HTTPBearer()

auth2=OAuth2PasswordBearer(tokenUrl='token')


def get_user(db:Session,username:str):
    return db.query(UserModel).filter(UserModel.username==username).first()

def get_current_user(token:str=Depends(auth2),session:Session=Depends(get_db)):
    exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Incorrect username or password",
                            headers={"WWW-Authenticate": "Bearer"},)
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise exception
        token_data = TokenData(username=username)
    except InvalidTokenError:
        raise exception
    user = get_user(session, username=token_data.username)
    if user is None:
        raise exception
    return user
