from datetime import datetime, timedelta, timezone

from fastapi import Depends, FastAPI, Header, HTTPException
from jose import jwt

app = FastAPI()

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"

def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })
    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return token

# Login API(Token Generate) 
@app.post("/login")
def login(username:str, password:str):
    if username != "admin" or password != "1234":
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token({"sub":username})
    return {
        "access-token":token
    }


# Token verify 
def verify_token(token:str = Header(NotImplemented)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
        

# protected route 
@app.get("/secure")
def secure_data(user = Depends(verify_token)):
    return {
        "message":"This is a secure data",
        "user":user
    }

    