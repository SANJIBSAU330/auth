from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext 
import jwt

SECRET_KEY='c98034803b96082939846dc7317a0d99fd3a2a5fdb2f5843edafe3194b1322ce'
ALGORITHM='HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 1

pwd_context=CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt