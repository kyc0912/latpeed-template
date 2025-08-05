from app.ai.agent_simple import app
from fastapi import APIRouter
from langchain_core.messages import HumanMessage
from pydantic import BaseModel

class MessageRequest(BaseModel):
    message: str

router = APIRouter()

@router.post("/ai-agent")
async def ai_agent(request:MessageRequest):
    messages = [HumanMessage(content=request.message)]
    return app.invoke({"message": messages})


