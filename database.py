from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql://postgres:12345@localhost:5433/telusko"
engine=create_engine(db_url)
session=sessionmaker(autoflush=False, autocommit=False, bind=engine)