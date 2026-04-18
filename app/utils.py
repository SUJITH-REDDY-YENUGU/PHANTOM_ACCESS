import secrets
from datetime import datetime,timedelta

def generate_token():
    return secrets.token_urlsafe(16)

def calculate_expiration(expires_in_minutes):
    return datetime.utcnow() + timedelta(minutes=expires_in_minutes)

from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str):
    return pwd_context.verify(plain, hashed)