from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
def inicio():
    return {"message": "Minha primeira API com FastAPI"}