from fastapi import FastAPI

app=FastAPI(
    title="Genesis AI",
    version="0.1.0",
    description="Your Intelligent Desktop Companion"
)

@app.get("/")
def root():
    return{
        "message": "Welcome to Genesis AI ",
        "status": "online"
    }