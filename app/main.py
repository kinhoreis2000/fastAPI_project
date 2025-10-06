from typing import Optional
from fastapi import FastAPI, HTTPException, Response, status
from fastapi.params import Body  # To take the content from the request
from fastapi.params import Path  # To take the Path from the request
from pydantic import BaseModel  # To describe how the request should look like
from random import randrange  # to crate a random number
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()
# @ signfica que ele tá memorizando a função abaixo e nesse caso convertendo para http method usando get.


class Post(BaseModel):
    title: str
    content: str
    published: bool = True

try: 
    conn = psycopg2.connect(host = 'localhost',database = 'fastAPI',user = 'postgres',password = 'ADMIN', cursor_factory=RealDictCursor)
    cursor = conn.cursor()
    print('Database Connection succesfull!')

except psycopg2.Error as error: 
    print('Connection to the database Problem')
    print('Error::', error)



my_posts = [{"title": "title of post 1", "content": "Content of post 1", "id": 1}, {
    "title": "title of post 2", "content": "Content of post 2", "id": 2}]


def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p


def delete_post(id):
    for p in my_posts:
        if p["id"] == id:

            my_posts.remove(p)
            return my_posts
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail='The post you asked to delete doesnt exist')


def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p['id'] == id:
            return i


@app.get("/")
def root():
    return {"Hello": 4}


@app.get("/posts")
def get_posts():
    return {"data": my_posts}


@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_posts(post: Post):
    post_dict = post.dict()
    post_dict['id'] = randrange(0, 10000000)
    my_posts.append(post_dict)

    return {"data": post_dict}


@app.get("/posts/{id}")
def get_post_by_id(id: int):
    post = find_post(id)

    # Se o post não for encontrado depois de procurar na lista inteira
    if not post:
        # Levanta uma exceção que o FastAPI converte em uma resposta HTTP 404
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id {id} was not found")

    # Se o post foi encontrado, simplesmente o retorne
    return post


@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post_by_id(id: int):
    delete_post(id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/posts/{id}", status_code=status.HTTP_202_ACCEPTED)
def update_post(id: int, post: Post):
    index = find_index_post(id)
    if index == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='post with the id you asked doesnt exist')
    post_dict = post.dict()
    post_dict['id'] = id
    my_posts[index] = post_dict
    return {"message": "Post updated"}
