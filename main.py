from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()
import os


load_dotenv()

app = FastAPI()

@app.get('/')
async def root():
    return {
        'Hello ' : 'There'
    }

