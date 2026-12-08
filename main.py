from fastapi import FastAPI
import secrets
import string

app = FastAPI(
    title="PassFlow API",
    description="A simple password generator API",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to PassFlow API"
    }