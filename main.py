from datetime import timedelta
from fastapi import APIRouter,FastAPI ,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm
from auth import *
from database import get_db,create_db
from schemas import *
from security import *

#Router=APIRouter()
app=FastAPI()
@app.on_event('startup')
def create_db_tables():
    create_db()



@app.post("/register",response_model=UserInDB)
def register(user_in:UserIN,session:Session=Depends(get_db)):
    db_user=get_user(session,username=user_in.username)
    if db_user:
        raise HTTPException(status_code=400,detail="username already register")
    
    db_user=session.query(UserModel).filter(UserModel.email==user_in.email).first()
    if db_user:
        raise HTTPException(status_code=400,detail="email already register")
    
    hashed_password=get_password_hash(user_in.password)
    db_user=UserModel(**user_in.dict(exclude={"password"}),hashed_password=hashed_password)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

@app.post("/token",response_model=Token)
def login_for_access_token(
    form_data:OAuth2PasswordRequestForm=Depends(),session:Session=Depends(get_db),) -> Token:
    user = get_user(session,username=form_data.username)

    if not user or not pwd_context.verify(form_data.password,user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")


@app.get('/conversation')
def read_conversation( current_user:UserInDB=Depends(get_current_user)):
    return current_user.username