from fastapi import FastAPI, Request
from dotenv import load_dotenv
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

load_dotenv()
import os


load_dotenv()

# App Config

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# App Routes

@app.get('/', response_class=HTMLResponse)
async def index(request : Request):

    james = 'Hello There'

    return templates.TemplateResponse(
        request=request,
        name='index.html',
        context= {
            'jack' : "Sparrow",
            'hello' : james
        }
    )
    

