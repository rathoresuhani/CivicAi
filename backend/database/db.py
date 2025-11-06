from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# SQLite Database (You can change this to MySQL later if required)
DATABASE_URL = "sqlite:///./civic_ai.db"

# Create database engine
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}  # Required for SQLite
)

# Create session for database interaction
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()

# Dependency function for FastAPI routes to use database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

