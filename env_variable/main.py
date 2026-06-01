import os

from config import settings
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

load_dotenv()
# Allowed Origins for CORS
# origins = os.getenv("ORIGINS")
# SECRET_KEY = os.getenv("SECRET_KEY")
# DB_URL = os.getenv("DB_URL")

app.add_middleware(
    CORSMiddleware,
    allow_origins = settings.origins, #allowed FE
    allow_credentials = True,
    allow_methods = ["*"], #GET, POST, PUT, DELETE
    allow_headers = ["*"]
)

@app.get("/")
def home():
    return{
        "message": "CORS Enabled API running"
    }