from sqlmodel import create_engine
from sqlalchemy.pool import StaticPool
import os

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create engine based on database type
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    poolclass=StaticPool if DATABASE_URL.startswith("sqlite") else None
)


def get_session():
    from sqlmodel import Session
    with Session(engine) as session:
        yield session