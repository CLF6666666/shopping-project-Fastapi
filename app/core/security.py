from datetime import datetime,timedelta,timezone
from app.schemas.customer import Token
import bcrypt
import jwt

from app.config import settings


def hash_password(password):
    hash_pd = bcrypt.hashpw(password.encode('utf-8'),
                            bcrypt.gensalt()).decode('utf-8')
    return hash_pd

def check_password(password,
                   hashed_password):
    try:
        result = bcrypt.checkpw(password.encode('utf-8'),
                            hashed_password.encode('utf-8'))
        return result
    except ValueError:
        return False

def create_token(username):
    expire_time = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    token_base = {'sub': username,
                  'exp': expire_time}
    access_token = jwt.encode(token_base.copy(),settings.secret_key,algorithm='HS256')
    return Token(access_token=access_token)

def get_token_base(access_token):
    token_base = jwt.decode(access_token,settings.secret_key,algorithms='HS256')
    return token_base

