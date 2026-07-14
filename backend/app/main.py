from fastapi import FastAPI
from app.core.config import APP_NAME, VERSION

app=FastAPI(
    title="APP_NAME",
    version="VERSION",
    description="Your Intelligent Desktop Companion"
)

@app.get("/")
def root():
    return{
        "message": "Welcome to Genesis AI ",
        "status": "online"
    }