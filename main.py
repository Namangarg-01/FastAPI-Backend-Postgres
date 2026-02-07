from fastapi import FastAPI , Response, status, HTTPException, Depends #HTTP_Exception, status, Response are the ways to raise the error and customize them
from fastapi.params import Body
from pydantic import BaseModel # this is used to define our schema 
from typing import Optional, List
from random import randrange
import psycopg2 #This library is used to connect to the Postgre database 
from psycopg2.extras import RealDictCursor
import time
from schemas import Post, Postsent, UserCreate, UserSent
from utils import hash

from sqlalchemy.orm import Session
import models
from database import engine, get_db
from routers import post, user


models.Base.metadata.create_all(bind = engine) #Creates table in database if donot exists 

app = FastAPI()

while True:
    try: 
        conn = psycopg2.connect(host='localhost', database='fastapi', user='postgres', password = 'Naman@123', cursor_factory = RealDictCursor)
        # RealDictCursor gives the column name and the values
        cursor = conn.cursor()
        print("Database connection was successful")
        break
    except Exception as error:
        print("Connecting Database Failed")
        print(f"Error was : {error}") # There can be a issue with this loop when working with password as it stores the password in its cache and even 
        #after updating if server is not started it keep going in the loop 
        if "password authentication failed" in str(error):
            print("Re write the password")
            break #To stop the issue with wrong password we are getting out of the loop and when password is re written restart the server
        time.sleep(2)

class Post_update(BaseModel):
    title : Optional[str] = None
    content : Optional[str] = None
    published : Optional[bool] = None
    rating : Optional[int] = None

my_post = []

def find_post(id):
    for p in my_post:
        if p["id"] == id:
            return p

app.include_router(post.router) #Including this will sent the requests to the post.py and see the match and respons to the request 
app.include_router(user.router)

@app.get('/')  #Decorator converts this function to a path operation 
async def root():  #async is used when we are doing some asynchronous tasks 
    return {'message': 'Hello World How is it !!'} #Fast API will concert this dict into json 
 
# uvicorn main:app 
# this is used to start our server 
# ctrl c to restart our server 
# uvicorn main:app --reload 
# This line will automatically restart the server whenever the change is made in the code 


