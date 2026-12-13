from app.core.config import settings
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine


engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)

SessionLocal  = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()
