from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

class UserNotFoundException(Exception):
    def __init__(self, name: str):
        self.name = name

@app.exception_handler(UserNotFoundException)
def user_not_found_exception_handler(request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={"message": f"User '{exc.name}' not found"}
    )   

@app.get("/user/{name}")
def get_user(name: str):
    if name != "Saad":
        raise UserNotFoundException(name=name)
    return {"name": name}

# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     if user_id != 1:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )
#     return {
#             "id":1, 
#             "name":"Saad"
#         }