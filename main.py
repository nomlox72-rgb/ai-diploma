from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from detect import analyze
from db import logs

app = FastAPI()

app.mount("/static", StaticFiles(directory="."), name="static")

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/detect")
async def detect(file: UploadFile = File(...)):

    data = await file.read()

    result = analyze(data)

    logs.insert_one({
        "result": result
    })

    return result
