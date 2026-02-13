from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
from .config import SECRET_KEY, ALGORITHM

pwd = CryptContext(schemes=["bcrypt"])


def hash_password(password):
    return pwd.hash(password)


def verify_password(plain, hashed):
    return pwd.verify(plain, hashed)


def create_token(data: dict):
    data["exp"] = datetime.utcnow() + timedelta(hours=10)
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
