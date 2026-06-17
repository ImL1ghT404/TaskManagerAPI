from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
from config import DATABASE_URL

engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(bind=engine)

db=SessionLocal()

def get_db():
    try:
        yield db
    finally:
        db.close()


Base=declarative_base()