from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from datetime import date
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
context = {}

@app.get("/")
async def home(request: Request): 
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"context": context}
    )
@app.post("/add")
async def add_aluno(request: Request):
    form = await request.form()
    
    context[f"{len(context) + 1}"] = form.get("nome")

    return RedirectResponse(url="/", status_code=303)