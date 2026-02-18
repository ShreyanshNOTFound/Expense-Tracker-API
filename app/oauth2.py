# importing modules and files
from datetime import datetime, timedelta, timezone
from authlib.jose import JoseError, jwt
from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from app.config.config import settings
from sqlalchemy.orm import Session
from app.db import get_db
from app.models.models import Users
from sqlalchemy import select

# scheme for verify token function
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/login')

# a function to create an access token 
def create_access_token(data: dict):
    header = {'alg': settings.algorithm}
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expiry_minutes)
    payload = data.copy()
    payload.update({'exp': expire})
    return jwt.encode(header, payload, settings.secret_key).decode('utf-8')

# a function to verify token 
def verify_token(token: str, credentials_exception) -> str:
    try:
        claims = jwt.decode(token, settings.secret_key)
        claims.validate()
        username = claims.get('sub')
        if username is None:
            raise credentials_exception
        return username
    except JoseError:
        raise credentials_exception
    
# a function to get current user from token 
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> Users:
    credentials_exception = HTTPException(status_code=401, detail="Couldn't Validate Credentials.", headers={"WWW-Autheticate": "Bearer"})
    
    token = verify_token(token, credentials_exception)
    
    stmt = select(Users).where(Users.email == token)
    user = db.execute(stmt).scalar_one()
    
    return user