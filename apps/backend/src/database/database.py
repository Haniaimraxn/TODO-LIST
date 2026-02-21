from sqlmodel import create_engine, Session
from sqlalchemy.pool import StaticPool, QueuePool
import os
import logging
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure logging
logger = logging.getLogger(__name__)

# Get database URL from environment
# Default to SQLite for development, but production should use Neon PostgreSQL
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Detect database type and configure accordingly
IS_SQLITE = DATABASE_URL.startswith("sqlite")

if IS_SQLITE:
    # SQLite configuration (for local development/testing)
    connect_args = {"check_same_thread": False}
    poolclass = StaticPool
    logger.info("Using SQLite database (development mode)")
    # Create engine with SQLite-compatible configuration
    engine = create_engine(
        DATABASE_URL,
        connect_args=connect_args,
        poolclass=poolclass,
        echo=os.getenv("SQL_ECHO", "false").lower() == "true"  # SQL logging for debugging
    )
else:
    # PostgreSQL configuration (production with Neon)
    connect_args = {}
    poolclass = QueuePool
    logger.info("Using PostgreSQL database (production mode)")
    # Create engine with PostgreSQL configuration
    engine = create_engine(
        DATABASE_URL,
        connect_args=connect_args,
        poolclass=poolclass,
        pool_size=20,  # Connection pool size for PostgreSQL
        max_overflow=40,  # Max overflow connections for PostgreSQL
        pool_pre_ping=True,  # Enable connection health checks for PostgreSQL
        echo=os.getenv("SQL_ECHO", "false").lower() == "true"  # SQL logging for debugging
    )


def get_session():
    """Database session generator for dependency injection"""
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()


def init_db():
    """Initialize database tables (for development only)"""
    from sqlmodel import SQLModel
    from ..models import user, todo  # Import models to register them
    
    if IS_SQLITE:
        # Only create tables automatically for SQLite (development)
        # For PostgreSQL, use Alembic migrations
        SQLModel.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully")
    else:
        logger.info("Production database detected - using Alembic migrations")


def get_engine():
    """Get the database engine for migrations"""
    return engine