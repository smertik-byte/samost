import random

from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class NameRequest(BaseModel):
    name: str


@app.get("/api/status")
def get_status():
    return {"status": "API is running"}


@app.get("/api/pc")
def get_pc_info():
    import platform
    return {
        "system": platform.system(),
        "node": platform.node(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
    }


@app.get("/api/random-number")
def get_random_number():
    return {"random_number": random.randint(1, 100)}


@app.post("/api/sayhello")
def say_hello(request: NameRequest):
    return {"message": f"Привет, {request.name}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("san:app", host="127.0.0.1", port=8000, reload=True)