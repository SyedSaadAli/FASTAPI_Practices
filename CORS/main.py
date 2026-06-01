from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allowed Origins for CORS
origins = [
    "http://localhost:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins, #allowed FE
    allow_credentials = True,
    allow_methods = ["*"], #GET, POST, PUT, DELETE
    allow_headers = ["*"]
)

@app.get("/")
def home():
    return{
        "message": "CORS Enabled API running"
    }