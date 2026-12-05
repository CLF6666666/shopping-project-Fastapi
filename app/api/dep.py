from fastapi.security import OAuth2PasswordBearer
from app.database import get_db,AsyncSession
from fastapi import Depends,HTTPException
from app.core.security import get_token_base,jwt
from app.crud.customer import get_by_name

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_current_customer(token: str=Depends(oauth2_scheme),
                        db: AsyncSession = Depends(get_db)):
    try:
        token_base = get_token_base(token)
    except jwt.PyJWTError:
        raise HTTPException(status_code=401,
                            detail="无效登录凭证")
    customer_name = token_base["sub"]
    owner = await get_by_name(db,customer_name)
    return owner.id