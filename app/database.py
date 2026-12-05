from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, mapped_column
from app.config import settings
from sqlalchemy import DateTime,func

async_engine = create_async_engine(settings.database_url,
                                   echo = settings.debug,
                                   pool_size = 10,
                                   max_overflow = 10)

class Base(DeclarativeBase):
    create_time = mapped_column(type_ = DateTime,
                                insert_default=func.now(),
                                comment = '创建时间')

AsyncSessionLocal = async_sessionmaker(bind = async_engine,
                                       class_ = AsyncSession,
                                       expire_on_commit = False)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


