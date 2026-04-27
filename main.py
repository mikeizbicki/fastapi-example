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
    """
    Login via GET request - INSECURE! Password visible in URL.
    This is for educational purposes to demonstrate why GET should not be used for sensitive data.
    """
    if username and password:
        message = f"Received credentials via GET (INSECURE!)<br>Username: {username}<br>Password: {password}"
    else:
        message = "No credentials provided. Try: /login_get?username=admin&password=secret"
    
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login GET (Insecure)</title>
</head>
<body>
    <h1>Login via GET (INSECURE!)</h1>
    <p style="color: red;"><strong>Warning:</strong> Credentials are visible in the URL!</p>
    <p>{message}</p>
    <form method="get" action="/login_get">
        <label>Username: <input type="text" name="username"></label><br><br>
        <label>Password: <input type="text" name="password"></label><br><br>
        <button type="submit">Login (GET)</button>
    </form>
</body>
</html>
"""


@app.post("/login_post", response_class=HTMLResponse)
async def login_post(username: str = Form(...), password: str = Form(...)):
    """
    Login via POST request - credentials sent in request body, not URL.
    """
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login POST</title>
</head>
<body>
    <h1>Login via POST</h1>
    <p>Received credentials via POST (credentials in request body, not URL)</p>
    <p>Username: {username}</p>
    <p>Password: {password}</p>
</body>
</html>
"""


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
