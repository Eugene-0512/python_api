from typing import AsyncGenerator

from fastapi import Depends
from fastapi_users.db import SQLAlchemyBaseUserTableUUID, SQLAlchemyUserDatabase
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine

from fastapi_users_db_sqlalchemy.access_token import (
    SQLAlchemyAccessTokenDatabase,
    SQLAlchemyBaseAccessTokenTableUUID,
)
from sqlalchemy.ext.declarative import DeclarativeMeta, declarative_base

from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql+asyncpg://postgres:1234@localhost/fast_api"
Base: DeclarativeMeta = declarative_base()
# postgresql+asyncpg://postgres:1234@localhost/fast_api   was sqlite+aiosqlite:///./test.db
# 'postgresql+asyncpg://user:password@host:port/name'

class User(SQLAlchemyBaseUserTableUUID, Base):
    pass

class AccessToken(SQLAlchemyBaseAccessTokenTableUUID, Base):
    pass
"""class AccessToken(SQLAlchemyBaseAccessTokenTableUUID, Base):
    pass - an old version of SQLAlchemyAccessTokenTableUUID"""

engine = create_async_engine(DATABASE_URL)
async_session_maker = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session


async def get_user_db(session: AsyncSession = Depends(get_async_session)):
    yield SQLAlchemyUserDatabase(session, User)

async def get_access_token_db(
    session: AsyncSession = Depends(get_async_session),
):  #
    yield SQLAlchemyAccessTokenDatabase(session, AccessToken)


"""async def get_access_token_db(
    session: AsyncSession = Depends(get_async_session),
):  #
    yield SQLAlchemyAccessTokenDatabase(session, AccessToken) - an old version of get_access_token_db"""