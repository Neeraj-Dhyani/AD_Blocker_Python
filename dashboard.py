from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from dataBase import top_domain, total_blocks, latest_blocks

app = FastAPI()
template = Jinja2Templates(directory="templates")

@app.get("/")
def dash_board(request:Request):
    return template.TemplateResponse(
        request=request,
        name="index.html",
        context={
        "top_domain":top_domain(),
        "total_blocks":total_blocks(),
        "letest_block":latest_blocks()
    })