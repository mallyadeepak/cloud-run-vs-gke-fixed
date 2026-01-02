import time
import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Hello from the same container 👋",
        "platform": os.getenv("PLATFORM", "unknown"),
        "service": os.getenv("K_SERVICE"),
        "instance": os.getenv("HOSTNAME"),
    }

@app.get("/work")
def work(seconds: int = 2):
    time.sleep(seconds)
    return {
        "status": "done",
        "seconds": seconds,
    }
