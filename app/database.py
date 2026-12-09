import os

from dotenv import load_dotenv
from sqlalchemy import create_engine , URL
from sqlalchemy.orm import sessionmaker , DeclarativeBase

#loading the environment variables from .env
load_dotenv()

#reading the database configuration
DATABASE_URL = URL.create(
    drivername = "postgresql+psycopg",
    username = os.getenv("DB_USER"),
    password = os.getenv("DB_PASSWORD"),
    host = os.getenv("DB_HOST"),
    port = int(os.getenv("DB_PORT" , "5432")),
    database = os.getenv("DB_NAME")
)

#Creating An SQLAlchemy Engine
engine = create_engine(
    DATABASE_URL,
    echo = True,
    pool_pre_ping = True
)

#Creating a Session factory
SessionLocal = sessionmaker(
    bind = engine,
    autoflush = False,
    autocommit = False
)

#BaseClass for our database models
class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()