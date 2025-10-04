import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = os.getenv("POSTGRESQL_URL", "postgresql://postgres:1234@localhost/fast_api")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()









"""import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = os.getenv("POSTGRESQL_URL", "postgresql://postgres:1234@localhost/fast_api")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ⛔ вот это перенести вниз:
if __name__ == "__main__":
    conn = engine.connect()
    print(conn.get_isolation_level())"""













"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

from sqlalchemy import create_engine

from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#SQLALCHEMY_DATABASE_URL = 'sqlite:///./database.db'
#SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:1234@localhost/fast_api'
SQLALCHEMY_DATABASE_URL = os.getenv("POSTGRESQL_URL", "postgresql://postgres:1234@localhost/fast_api")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

conn = engine.connect()
print(conn.get_isolation_level())






from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base  # ✅ новый импорт Base


# Для SQLite (если вдруг пригодится позже)
# SQLALCHEMY_DATABASE_URL = 'sqlite:///./database.db'
SQLALCHEMY_DATABASE_URL = os.getenv("POSTGRESQL_URL")
# --> was 'postgresql://postgres:1234@localhost/fast_api'
# ✅ современный способ создания движка
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=True, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

# ✅ современный Base
Base = declarative_base()

# Проверка соединения (опционально)
with engine.connect() as conn:
    print(conn.get_isolation_level())"""







