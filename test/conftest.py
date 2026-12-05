
import pytest_asyncio
from httpx2 import ASGITransport,AsyncClient
from sqlalchemy import pool
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from app import models
from app.database import Base,get_db
from app.config import settings
from app.main import app

test_engine = create_async_engine(settings.test_database_url,
                                  echo=settings.debug,
                                  poolclass = pool.StaticPool,
                                  connect_args = {'check_same_thread': False})

@pytest_asyncio.fixture(scope="function",autouse=True)
async def create_test_tables():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@pytest_asyncio.fixture(scope="function")
async def get_session():
    async with test_engine.connect() as connection:
        transaction = await connection.begin()
        session = AsyncSession(bind= connection,
                               join_transaction_mode = 'create_savepoint',
                               expire_on_commit= False)
        yield session
        await session.close()
        await transaction.rollback()
        await test_engine.dispose()


@pytest_asyncio.fixture(scope="function")
async def client(get_session):
    async def override_get_db():
        yield get_session
    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app = app)
    async with AsyncClient(transport=transport,
                           base_url='http://test') as ac:
        yield ac
    app.dependency_overrides.clear()

@pytest_asyncio.fixture(scope="function")
async def auth_headers(client):
    await client.post("api/v1/auth/register",
                      json = {'customer_name':'chen',
                              'email':'20456@qq.com',
                              'password':'123456'})
    resp = await client.post("api/v1/auth/login",
                             data = {'username':'chen',
                                     'password':'123456'})
    return {'Authorization': f'Bearer {resp.json()["access_token"]}'}

