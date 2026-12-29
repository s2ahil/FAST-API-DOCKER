from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def hello():
    return {"msg": "/uppercase for converting text "}

@app.get("/health")
def health():
    return {"status": "ok"}

class uppercase(BaseModel):
    text: str

@app.post("/uppercase")
def capitalize(req: uppercase):
    uppercase_text = req.text.upper()
    return {"uppercase_text : ": uppercase_text}
