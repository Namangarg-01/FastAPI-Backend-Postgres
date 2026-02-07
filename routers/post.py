import models, schemas
from typing import List
from fastapi import FastAPI , Response, status, HTTPException, Depends , APIRouter
from fastapi import status
from database import get_db

from sqlalchemy.orm import Session
from schemas import Postsent, PostCreate, Post

router = APIRouter()

@router.get("/posts", response_model=List[Postsent]) #Telling that we want a list of the entries in particular schema 
def test_posts(db: Session = Depends(get_db)): #Use these commands to connect to the database and create a session to that endpoint 
    posts = db.query(models.Post).all() #grab evey single entry from the post table
    #here in database object we are making query
    # When we print data posts without all we can see that query returns a regular sql statement 
    return posts #Returning list of Posts 
    # return {'message': posts } #model.Post to tell to take data from posts table and .all to get all the data from the table 

#If both have same path then FastAPI looks for the first match

# @app.get('/posts')
# def get_posts():
#     # Now we query the table we just created
#     cursor.execute(""" SELECT * FROM "Posts"; """)
#     posts = cursor.fetchall()
#     return {"data": posts}

# @app.post('/create_posts', status_code=status.HTTP_201_CREATED)
# def create_posts(post: Post): #It will extract all the fields from the body and convet that into a python dict
#     #Here all our entries is converted to a pydantic model and to get the data in the form of dictionary just use .dict
#     post_dict = post.dict()
#     post_dict['id'] = randrange(0,100000)
#     my_post.append(post_dict)
#     return {'new_post' : post_dict} #use "" when extracting data from params
# #title str, content str

@router.post('/create_post', status_code=status.HTTP_201_CREATED, response_model = Postsent)
def create_post(post: Post, db: Session = Depends(get_db)):
    # new_post = models.Post(title = post.title, content = post.content, published = post.published)
    #print(**post.dict()) # ** to unpack the dictionary
    new_post = models.Post(**post.dict()) #It will do the same exact thing but useful when working with too many entries 
    db.add(new_post)
    db.commit() #Whenever making a entry to the database use commit 
    db.refresh(new_post)
    return new_post


# @app.post('/create_post', status_code=status.HTTP_201_CREATED)
# def create_post(post: Post):
#     #If put data in the sql statement then someone can try to put some SQL Statement in the content and do sql manipulation attack
#     cursor.execute(""" INSERT INTO "Posts" ("Title", "Content", "Published") VALUES (%s, %s ,%s) RETURNING *; """,
#                    (post.title, post.content, post.published))
#     new_posts = cursor.fetchone()
#     conn.commit()
#     return {'data': new_posts}

#CRUD 
#Update -> put (update whole), patch(update some part) 

# @app.get('/get_post/{id}') #id is the path parameter 
# def get_post(id: int, response :Response): #Converting here will keep a check here only if the entered id is a int only so we need not to check afterwords
#     print(type(id))
#     post = find_post(id)
#     if not post:
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {'message' : 'Post with ID was not found'}
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} was not found")
#     return {"post_detail": post}

@router.get('/get_posts/{id}', status_code=status.HTTP_200_OK, response_model= Postsent)
def get_post(id : int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id).first() #As unique Id if done all then it will keep on looking after getting one, so to avoid resource wastage do .first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Query with id:{id} not found")
    return post 


# @app.get('/get_post/{id}')
# def get_id(id: int, response : Response):
#     cursor.execute(f""" SELECT * FROM "Posts" WHERE "Id" = %s; """, (str(id),)) #Not taking str directly because, then user can type anything in the string 
#     post_data = cursor.fetchone() #Putting in extra , with str(id) can fix some issues
#     if not post_data:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post of id : {id} not found")
#     return {'data': post_data}

@router.get("/posts/latest", response_model= Postsent)
def latest(db : Session = Depends(get_db)):
    post = db.query(models.Post).order_by(models.Post.id.desc()).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Entry with id: {id} does not exists")
    return post

# @app.get("/posts/latest") #Placement of these urls is important because if above one was /posts/{id} then it will try to match latest with id and throw an error 
# def get_latest_post():
#     post = my_post[len(my_post)-1]
#     return {"detail": post}

# def get_index(id):
#         for i,p in enumerate(my_post): # here we require the index to delete the element from the list
#             if p['id'] == id:
#                 return i

# @app.delete("/del_post/{id}", status_code=status.HTTP_204_NO_CONTENT) #When use 204, we conot get the response 
# def delete_post(id :int):
#     index = get_index(id)
#     if index == None:
#         return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'post with id {id} does not exists.')
#     return Response(status_code=status.HTTP_204_NO_CONTENT) #Also no errors

@router.delete("/del_posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int, db: Session= Depends(get_db)):
    post = db.query(models.Post).filter(models.Post.id == id)
    post.delete(synchronize_session=False) #According to this, even after deletion of the post the post object do hold the data deleted , until session refereshed 
    db.commit()
    if post.first()==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Entry with id: {id} donot exists")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# @app.delete("/del_posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_post(id :int):
#     cursor.execute(""" DELETE FROM "Posts" WHERE "Id" = %s RETURNING *; """, (str(id),))
#     post_data = cursor.fetchone()
#     conn.commit() #When making any changes in the table use conn.commit() to commit the changes
#     if post_data == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Data with id : {id} not found")
#     return Response(status_code=status.HTTP_204_NO_CONTENT)


# @app.put("/update/{id}")
# def update_post(id: int, post : Post):
#     index = get_index(id)
#     if index == None:
#         return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'post with id {id} does not exixts.')
#     post_dict = post.dict() # Taking the updated data 
#     post_dict['id'] = id #giving the same id to this data 
#     my_post[index] = post_dict # At the index in my_posts it will update the data  
#     return {'message': post_dict}

@router.put('/update/{id}', response_model=Postsent)
def Update(id: int,post: Post, db : Session = Depends(get_db)):
    post_query = db.query(models.Post).filter(models.Post.id == id) #It stored the query 
    posts = post_query.first() #It stored the post 
    if posts == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Entry with id: {id} does not exists.")
    post_query.update(post.dict(), synchronize_session=False) #Give paramter in the query 
    db.commit()
    return post_query.first() #using same query to get the post updated

# @app.put("/update/{id}")
# def Update(id: int, post: Post_update):
#     cursor.execute(""" UPDATE "Posts" SET "Title" = %s WHERE "Id" = %s RETURNING *;""", (post.title, (str(id),)) )
#     post_data = cursor.fetchone()
#     conn.commit()
#     if post_data == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Data with Id {id} does not exists")
#     return {'Done': post_data}


# @app.patch('/Update_patch/{id}')
# def update_some(id: int, post: Post_update):
#     index = get_index(id)
#     if index == None:
#         return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= f"Post with id {id} does not exists")
#     data = my_post[index]
#     updated = post.dict(exclude_unset=True) # It will only update the field given by the user
#     data.update(updated)
#     my_post[index] =  updated
#     return { "message" : "Data is updated"}