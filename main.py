from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from typing import Optional
from fastapi.responses import HTMLResponse
import uvicorn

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


@app.get("/example", response_class=HTMLResponse)
async def example():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Example</title>
</head>
<body>
    <h1>Hello, World!</h1>
</body>
</html>
"""


@app.get("/login_get", response_class=HTMLResponse)
async def login_get(username: Optional[str] = None, password: Optional[str] = None):
    return f"""
    <p>Username: {username}</p>
    <p>Password: {password}</p>
    """


@app.post("/login_post", response_class=HTMLResponse)
async def login_post(username: str = Form(...), password: str = Form(...)):
    """
    Login via POST request - credentials sent in request body, not URL.
    """
    return f"""
    <p>Username: {username}</p>
    <p>Password: {password}</p>
    """


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
