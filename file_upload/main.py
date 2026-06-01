import os
import shutil

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles

app = FastAPI()

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# URL: HTTP://localhost:8000/FILES/<FILENAME>
app.mount("/files",StaticFiles(directory=UPLOAD_DIR), name="files")

@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    filename = file.filename
    file_path = os.path.join(UPLOAD_DIR, filename)

    if not filename:
        raise HTTPException(status_code=400, detail="No file uploaded")
    
    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return{
        "message": "File uploaded successfully",
        "filename": filename,
        "url": f"/files/{filename}"
    }

@app.get("/files/{filename}")
def get_file(filename:str):
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return {
        "file_url": f"/files/{filename}"
    }

@app.get("/")
def home():
    return {
        "message": "File Uploaded api running"
    }