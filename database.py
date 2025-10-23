from sqlalchemy import create_engine; 
# act as connector for python application and database
from sqlalchemy.orm import sessionmaker, declarative_base;
# used to create sessions and map classes to database tables
from dotenv import load_dotenv;
# used to load environment variables from a .env file
import os;
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()


