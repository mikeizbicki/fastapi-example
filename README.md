# FastAPI Hello World with Jinja2 Templates

A simple demo showing how to use Jinja2 templates with FastAPI.

## Setup

```bash
pip install -r requirements.txt
```

## Run the app

```bash
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000 in your browser.

## Key Concepts

1. **Jinja2Templates** - Create an instance pointing to your templates folder
2. **TemplateResponse** - Returns rendered HTML, requires:
   - `request` - The FastAPI Request object (required by Jinja2)
   - `name` - Template filename
   - `context` - Dictionary of variables to pass to the template
3. **Template syntax** - Use `{{ variable }}` to insert values in HTML
