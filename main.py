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

@app.get("/generate")
def generate_password():
    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    password = "".join(
        secrets.choice(characters)
        for _ in range(16)
    )

    return {
        "password": password,
        "length": len(password)
    }