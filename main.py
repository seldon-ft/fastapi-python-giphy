from fastapi import FastAPI, Request
from dotenv import load_dotenv
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import requests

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

    api_key = os.environ.get('API_KEY')
    base_url = os.environ.get('BASE_URL')
    random = os.environ.get('RANDOM_BASE')

    print(base_url + random)
    headers = {
        'Authorization': api_key,
        'Content-Type': 'application/json'
    }

    gif = requests.get(base_url + random, headers=headers)
    print(gif)

    return templates.TemplateResponse(
        request=request,
        name='index.html',
        context= {
            'jack' : gif.json(),
        }
    )
    

