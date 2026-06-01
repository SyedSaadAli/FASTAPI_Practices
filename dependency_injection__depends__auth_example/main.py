from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI()

# def common_logic():
#     return {"message":"This is common logic"}

# @app.get("/home")
# def home(data = Depends(common_logic)):
#     return data

# def get_current_user():
#     return {
#         "name":"Saad"
#     }

# @app.get("/profile")
# def profile(data = Depends(get_current_user)):
#     return data


# @app.get("/dashboard")
# def dashboard(data = Depends(get_current_user)):
#     return 



def verify_token(token:str = Header(None)):
    if token != "mysecrettoken":
        raise HTTPException(status_code=401, 
                            detail="Unauthorized")
    return {
        "user":"Authorized User"
    }

@app.get("/secure-data")
def secure_data(user = Depends(verify_token)):
    return {
        "message":"This is secure data",
        "user": user
    }