import bcrypt
import jwt
import os
import datetime

SECRET_KEY = os.getenv("SECRET_KEY", "dev_secret")
ALGORITHM = "HS256"


# hash password
def hash_password(password: str):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


# verify password
def verify_password(password: str, hashed: str):
    return bcrypt.checkpw(password.encode(), hashed.encode())


# create JWT token
def create_token(data: dict):
    payload = data.copy()
    payload.update({
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
    })
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)