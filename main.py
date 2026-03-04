# main.py

from fastapi import FastAPI
from pydantic import BaseModel
from agent1 import TimetableAgent
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agent (keeps memory while server runs)
agent = TimetableAgent()


# Request body model
class UserInput(BaseModel):
    message: str


# Endpoint
@app.post("/ask_model")
def ask_model(user_input: UserInput):
    response = agent.chat(user_input.message)
    return {
        "response": response
    }

@app.get("/")
def home():
    return {"message": "Timetable Chatbot API is running 🚀"}