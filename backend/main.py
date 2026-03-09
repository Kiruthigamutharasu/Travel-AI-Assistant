from dotenv import load_dotenv
import os

load_dotenv()   #  THIS LOADS .env

from fastapi import FastAPI
from pydantic import BaseModel
from agent.agent import run_agent
from db.database import init_db

app = FastAPI()

init_db()


class ChatRequest(BaseModel):
    message: str
    session_id: str


@app.post("/chat")
def chat(req: ChatRequest):
    reply = run_agent(req.message, req.session_id)
    return {"response": reply}