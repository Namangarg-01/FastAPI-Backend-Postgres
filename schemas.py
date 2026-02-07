from pydantic import BaseModel,ConfigDict, EmailStr
from datetime import datetime

class Post(BaseModel): #It is doing all the validation for us and defining what type of data is to be given in a field
    title: str
    content: str
    published: bool = True #giving default  
    # rating: Optional[int] = None #It is Optional field if user does not provide it would be none 
    #We can make another schema also, but as the data is going to remain same, no need to make another schema

# class CreatePost(BaseModel):
#     title : str
#     content : str
#     published : bool = True

# class UpdatePost(BaseModel):
#     title : str 
#     content : str
#     published : bool 

class PostCreate(Post):
    pass 

# Using Schema We can define the respond also that is to be sent to the user 
 
class Postsent(BaseModel):
    title : str
    content : str
    published: bool #Pydnatic has bo idea how to work with sqlalchemy model
    created_at : datetime

    model_config = ConfigDict(from_attributes=True) # Tell Pydantic that it is not a dict and needed to be converted to dict 


class UserCreate(BaseModel):
    email : EmailStr #email-validator 
    password : str

class UserSent(BaseModel):
    id : int 
    email: EmailStr
    model_config = ConfigDict(from_attributes=True)
