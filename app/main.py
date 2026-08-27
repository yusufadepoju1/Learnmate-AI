from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from langchain_core.messages import HumanMessage

from app.graph import graph


app = FastAPI(
    title="LearnMate AI",
    description="Persistent AI Learning Assistant",
    version="1.0.0"
)


templates = Jinja2Templates(
    directory="templates"
)


class ChatRequest(BaseModel):
    message: str
    thread_id: str = "default"


@app.get(
    "/",
    response_class=HTMLResponse
)
async def home(request: Request):

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request
        }
    )


@app.post("/chat")
async def chat(request: ChatRequest):

    config = {
        "configurable": {
            "thread_id": request.thread_id
        }
    }

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=request.message
                )
            ]
        },
        config=config
    )

    response = result["messages"][-1]

    return {
        "response": response.content,
        "thread_id": request.thread_id
    }


@app.get("/health")
async def health():

    return {
        "status": "healthy",
        "application": "LearnMate AI"
    }