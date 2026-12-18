from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from backend import process_redesign_request, get_chat_history

app = FastAPI()

class RedesignRequest(BaseModel):
    room_photo: str
    budget_range: str
    design_theme: str

class RedesignResponse(BaseModel):
    redesign_plan: str
    suggestions: str

@app.post("/redesign", response_model=RedesignResponse)
async def redesign_room(request: RedesignRequest):
    try:
        redesign_plan, suggestions = process_redesign_request(request.room_photo, request.budget_range, request.design_theme)
        return RedesignResponse(redesign_plan=redesign_plan, suggestions=suggestions)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/chat-history")
async def chat_history():
    try:
        history = get_chat_history()
        return {"history": history}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))