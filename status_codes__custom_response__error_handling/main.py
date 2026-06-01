from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def index():
    return {"message":"User created"}

@app.get("/user")
def get_user():
    return {
        "status":"Success",
        "message":"User Fetched",
        "data":{
            "name":"John Doe",
            "age":30
        }
    }


@app.get("/users/{user_id}")
def get_user(user_id:int):
    if user_id != 1:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return {
        "id":1,
        "name":"Saad"
    }