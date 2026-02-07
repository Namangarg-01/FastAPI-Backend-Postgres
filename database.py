#Hanling Dtabase connection 
from sqlalchemy import create_engine #SQLALCHEMY donot know how to talk to database it need a Database Driver, so use postgres dtabase driver
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLALCHEMY_DATABASE_URL = 'postgresql://<username>:<password>@<ip-address/hostname>/<database_name>'

SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:Naman%40123@localhost/fastapi'

engine = create_engine(SQLALCHEMY_DATABASE_URL)
sessionlocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db(): #Code to make session to our database and close onces session is done 
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()