# importing modules and files
from fastapi import APIRouter, Body, Depends, HTTPException
from app.oauth2 import get_current_user
from sqlalchemy.orm import Session
from app.db import get_db
from sqlalchemy import select
from app.models.models import Users
from app.schemas.request import UpdateUserIn
from app.schemas.response import UserOut
from app.utils.functions import hash_password

# initializing the router obj
router = APIRouter(prefix="/users", tags=["Users"])


# an endpoint for updating credentials based out of current user
@router.put("/", response_model=UserOut, status_code=200)
def update_credentials(
    payload: UpdateUserIn = Body(),
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):
    
    stmt = select(Users).where(Users.email == payload.email)
    if db.execute(stmt).scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email Already In Use.")
    
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(user, key, value)

    user.password = hash_password(user.password)
    db.commit()
    db.refresh(user)
    
    return user


# an endpoint for deleting current user
@router.delete("/", status_code=204)
def delete_user(
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user),
):
    
    db.delete(user)
    db.commit()