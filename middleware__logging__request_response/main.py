import time

from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

@app.middleware("http")
async def log_middleware(request:Request, call_next):
    start_time = time.time()
    print(f"Request URL: {request.url}")
    print(f"Request Method: {request.method}")
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"Response Status Code: {response.status_code}")
    print(f"Path: {request.url.path}")
    print(f"Processing Time: {process_time:.4f} seconds")
    return response




# @app.middleware("http")
# async def my_middleware(request:Request, call_next):
#     print("Request Received")
#     response = await call_next(request)
#     print("Response Sent")
#     return response