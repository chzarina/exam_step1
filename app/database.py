# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

# Engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ORM asos
Base = declarative_base()

# DB sessionni olish uchun generator
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
