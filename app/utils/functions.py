# importing modules and files
from passlib.context import CryptContext

# initializing the cryptcontext obj for hashing & verifying passwords
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# a funtion for hashing passwords
def hash_password(password: str) -> str:
    return pwd_context.hash(password)


# a funtion for verifying hashed passwords
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)
