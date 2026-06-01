# import requests

# response = requests.get("https://jsonplaceholder.typicode.com/posts")

# data = response.json()
# print(data[:2])

from http.client import HTTPException

import requests
from fastapi import FastAPI

app = FastAPI()

# Get all data 
@app.get("/posts")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json()
    return data

# Get single post 
@app.get("/posts/{post_id}")
def get_posts(post_id: int):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail="Post not found")
    data = response.json()
    return data