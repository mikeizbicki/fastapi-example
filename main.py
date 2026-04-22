from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI()

# Set up Jinja2 templates directory
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    # Pass variables to the template
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "title": "Hello World",
            "greeting": "Hello",
            "target": "World",
        }
    )
