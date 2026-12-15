
from fastapi import FastAPI

app = FastAPI(title="NetIntel AI")

@app.get("/")
def home():
    return {"message": "Welcome to NetIntel AI"}

@app.get("/health")
def health():
    return {"status": "Running"}

@app.get("/devices")
def devices():
    return [
        {"hostname": "Router1", "ip": "192.168.1.1"},
        {"hostname": "Router2", "ip": "192.168.1.2"}
    ]
