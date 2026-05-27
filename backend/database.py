from sqlalchemy import create_engine, event, text
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.exc import OperationalError
import os
from dotenv import load_dotenv

load_dotenv()

# Database configuration
DATABASE_USER = os.getenv("DB_USER", "postgres")
DATABASE_PASSWORD = os.getenv("DB_PASSWORD", "314159")
DATABASE_HOST = os.getenv("DB_HOST", "localhost")
DATABASE_PORT = os.getenv("DB_PORT", "5432")
DATABASE_NAME = os.getenv("DB_NAME", "retail_ai")

DATABASE_URL = f"postgresql://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/{DATABASE_NAME}"

# Create engine with connection pool
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Test connections before using
    echo=False,  # Set to True for SQL debugging
    future=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

Base = declarative_base()

def get_db():
    """Dependency injection for database sessions"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    """Initialize database and create all tables"""
    try:
        # Create database if it doesn't exist
        # Must use separate engine with autocommit=True for CREATE DATABASE
        default_engine = create_engine(
            f"postgresql://{DATABASE_USER}:{DATABASE_PASSWORD}@{DATABASE_HOST}:{DATABASE_PORT}/postgres",
            isolation_level="AUTOCOMMIT"
        )
        
        try:
            with default_engine.connect() as conn:
                conn.execute(text(f"CREATE DATABASE {DATABASE_NAME}"))
                print(f"✓ Database '{DATABASE_NAME}' created")
        except Exception as e:
            if "already exists" in str(e):
                print(f"✓ Database '{DATABASE_NAME}' already exists")
            else:
                raise
        finally:
            default_engine.dispose()
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("✓ All tables created successfully")
        return True
    except OperationalError as e:
        print(f"✗ Database connection failed: {e}")
        return False
    except Exception as e:
        print(f"✗ Database initialization error: {e}")
        return False