from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

app = FastAPI()

# limiter setup 
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

# Error Handle
@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(reuest: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            "detail": "Too many Requests"
        }
    )

# Rate limiter API 
@app.get("/data")
@limiter.limit("5/minute")
def get_data(request: Request):
    return {
        "message":"Success"
    }