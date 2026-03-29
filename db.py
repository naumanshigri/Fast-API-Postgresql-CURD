from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:admin@localhost:5433/bookstore"


# engine = create_engine(SQLALCHEMY_DATABASE_URL)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    echo=True,           # Yeh true rakh lo taake detailed error dikhe
    pool_pre_ping=True   # Yeh important hai connection issues ke liye
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# def create_tables():
#     Base.metadata.create_all(bind=engine)


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")
