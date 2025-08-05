from langgraph.graph import StateGraph, START, END
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.graph.message import add_messages
from langchain_openai import ChatOpenAI
from typing import Annotated, TypedDict
from app.core.config import settings
model = ChatOpenAI(model="gpt-4o-mini");

class Graphstate(TypedDict):
    message:Annotated[list[BaseMessage], add_messages]

def generate(state:Graphstate):
    model = ChatOpenAI(model="gpt-4o-mini")
    messages = state["message"]
    response = model.invoke(messages)
    return {"message":messages+[response]}

workflow = StateGraph(Graphstate)
workflow.add_node("generate", generate)
workflow.add_edge(START, "generate")
workflow.add_edge("generate", END)

app = workflow.compile()