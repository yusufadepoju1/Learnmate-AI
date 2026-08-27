import os
import sqlite3

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import START, END, MessagesState, StateGraph
from langgraph.graph.message import RemoveMessage
from langgraph.checkpoint.sqlite import SqliteSaver

from app.prompt import SYSTEM_PROMPT


# Load environment variables
load_dotenv()



# Database / Persistent Memory


os.makedirs("memory", exist_ok=True)

db_path = "memory/memory.db"

conn = sqlite3.connect(
    db_path,
    check_same_thread=False
)



# LLM


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY")
)



# Summary Prompt


SUMMARY_PROMPT = """
You are responsible for summarizing a conversation between a student and
an AI learning assistant.

Create a concise but useful summary that preserves important information,
including:

- The student's name
- Learning goals
- Technical interests
- Projects being worked on
- Important preferences
- Previous questions
- Relevant learning context

The summary will be used as long-term conversation memory.

Do not include unnecessary details.
Do not invent information that was not provided by the student.
"""



# Graph State


class State(MessagesState):
    summary: str



# Conversation Summarization


def summarize_conversation(state: State) -> State:

    messages = state["messages"]

    # Do not summarize short conversations
    if len(messages) <= 6:
        return state

    previous_summary = state.get("summary", "")

    if previous_summary:
        summary_context = previous_summary
    else:
        summary_context = "No previous summary exists."

    prompt = f"""
Previous conversation summary:

{summary_context}

New conversation messages:

{messages}

Create an updated summary that preserves the important information
about the student and the learning conversation.
"""

    response = llm.invoke(
        [
            SystemMessage(content=SUMMARY_PROMPT),
            HumanMessage(content=prompt)
        ]
    )

    # Keep only the most recent two messages
    messages_to_remove = [
        RemoveMessage(id=message.id)
        for message in messages[:-2]
    ]

    return {
        "summary": response.content,
        "messages": messages_to_remove
    }



# LLM Node


def call_llm(state: State) -> State:

    messages = state["messages"]

    summary = state.get("summary", "")

    # Build the system message
    if summary:

        system_message = SystemMessage(
            content=f"""
{SYSTEM_PROMPT}

Previous conversation memory:

{summary}
"""
        )

    else:

        system_message = SystemMessage(
            content=SYSTEM_PROMPT
        )

    # Call the LLM
    response = llm.invoke(
        [system_message] + messages
    )

    return {
        "messages": [response]
    }



# Build LangGraph


builder = StateGraph(State)


builder.add_node(
    "summarize",
    summarize_conversation
)


builder.add_node(
    "llm",
    call_llm
)


builder.add_edge(
    START,
    "summarize"
)


builder.add_edge(
    "summarize",
    "llm"
)


builder.add_edge(
    "llm",
    END
)



# Persistent SQLite Checkpointer


memory = SqliteSaver(conn)



# Compile Graph


graph = builder.compile(
    checkpointer=memory
)