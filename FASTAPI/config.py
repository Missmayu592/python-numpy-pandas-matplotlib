from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# database connection
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@127.0.0.1:3306/testapplication"
 
engine = create_engine(SQLALCHEMY_DATABASE_URL)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

