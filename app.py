from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient
from typing import Optional

from bson import ObjectId

app = FastAPI()

# Mount static folder if it exists
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="Templates")

# Local Connection string (default local MongoDB instance)
conn = MongoClient("mongodb://localhost:27017/")


@app.get("/", response_class=HTMLResponse)
async def read_index(request: Request, query: Optional[str] = None):
    db = conn["notes_db"]
    
    # Filter notes if search query is provided
    filter_query = {}
    if query:
        filter_query = {
            "$or": [
                {"title": {"$regex": query, "$options": "i"}},
                {"desc": {"$regex": query, "$options": "i"}}
            ]
        }
        
    notes = list(db["notes"].find(filter_query))
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"notes": notes, "query": query or ""}
    )

@app.post("/", response_class=HTMLResponse)
async def add_note(
    request: Request,
    title: str = Form(...),
    desc: str = Form(...),
    important: bool = Form(default=False)
):
    db = conn["notes_db"]
    db["notes"].insert_one({
        "title": title,
        "desc": desc,
        "important": important
    })
    # Redirect to home page to trigger reloading notes
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete/{note_id}")
async def delete_note(note_id: str):
    db = conn["notes_db"]
    db["notes"].delete_one({"_id": ObjectId(note_id)})
    return RedirectResponse(url="/", status_code=303)

