from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

import os
load_dotenv()

Database_url=os.getenv('Database_url')
engine=create_engine(Database_url)
session=sessionmaker(bind=engine,autoflush=False)
Base=declarative_base()