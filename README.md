# FastAPI Hello World with Jinja2 Templates

A simple demo showing how to use Jinja2 templates with FastAPI.

## Setup

```bash
pip install -r requirements.txt
```

## Run the app

Option 1 - Run directly:
```bash
python main.py
```

Option 2 - Use uvicorn command:
```bash
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000 in your browser.

## Routes

- `/` - Hello world using Jinja2 template
- `/example` - Hello world using hard-coded HTML string

## Key Concepts

1. **Jinja2Templates** - Create an instance pointing to your templates folder
2. **TemplateResponse** - Returns rendered HTML, requires:
   - `request` - The FastAPI Request object (required by Jinja2)
   - `name` - Template filename
   - `context` - Dictionary of variables to pass to the template
3. **Template syntax** - Use `{{ variable }}` to insert values in HTML
4. **HTMLResponse** - Can also return raw HTML strings directly
