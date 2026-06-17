from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
from config import DATABASE_URL

engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Base=declarative_base()