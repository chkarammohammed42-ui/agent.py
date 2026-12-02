
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="LatineDrop AI Agent",
    description="وكيل الذكاء الاصطناعي لمنصة LatineDrop",
    version="1.0.0"
)

class AgentRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "status": "online",
        "agent": "LatineDrop AI Agent"
    }

@app.post("/agent")
def agent_chat(request: AgentRequest):
    return {
        "response": "تم استلام رسالتك بنجاح",
        "message": request.message
    }
