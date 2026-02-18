# importing modules and files
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.schemas.request import UserIn
from app.schemas.response import UserOut
from app.db import get_db
from app.models.models import Users
from app.utils.functions import hash_password, verify_password
from app.oauth2 import create_access_token

# initializing the router obj
router = APIRouter(prefix="/auth", tags=["Authentication"])

# an endpoint for creating new user
@router.post("/register", response_model=UserOut, status_code=201)
def register(payload: UserIn, db: Session = Depends(get_db)):
    
    user = Users(**payload.model_dump(exclude_unset=True))
    
    stmt = select(Users).where(Users.email == payload.email)
    if db.execute(stmt).scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email Already In Use.")
      
    user.password = hash_password(user.password)
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user


# an endpoint for signing the user
@router.post("/login", status_code=200)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    
    stmt = select(Users).where(Users.email == form_data.username)
    user =  db.execute(stmt).scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid Credentials.")
    
    if not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid Credentials.")
    
    access_token = create_access_token(data={'sub': form_data.username})
    return {'access_token': access_token, 'token_type': 'bearer'}
