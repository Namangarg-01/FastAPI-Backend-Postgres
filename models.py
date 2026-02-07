#with sqlalchemy we can store tables as models so we will define all the tables here 
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.sql.expression import null
from database import Base
from sqlalchemy.sql.sqltypes import TIMESTAMP

class Post(Base):
    __tablename__ = "posts" 
    id = Column(Integer, primary_key= True, nullable = False)
    title = Column(String, nullable=False)
    content = Column(String, nullable= False)
    published = Column(Boolean, server_default='TRUE', nullable=False) #Use server_default to set the data in the postgres
    created_at = Column(TIMESTAMP, server_default='now()')

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True,nullable=False)
    email = Column(String, nullable = False, unique = True)
    password = Column(String , nullable= False)
    created_at = Column(TIMESTAMP, server_default='now()')
    

