from fastapi import FastAPI
from pydantic import BaseModel
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# -----------------------
# MEMORY ROUTING STORAGE
# -----------------------
memory = {
    "emotion": [],
    "study": [],
    "safety": [],
    "general": []
}

# -----------------------
# MEMORY ROUTER
# -----------------------
def route_memory(user_message: str):
    msg = user_message.lower()

    if any(word in msg for word in ["sad", "depressed", "cry", "stress", "anxiety", "alone"]):
        return "emotion"

    if any(word in msg for word in ["exam", "marks", "result", "study", "score"]):
        return "study"

    if any(word in msg for word in ["suicide", "kill myself", "die"]):
        return "safety"

    return "general"


# -----------------------
# 1. Define Tools
# -----------------------

@tool
def positive_prompt_tool(text: str) -> str:
    """Encourages user and provides positive emotional support."""
    return (
        "I understand that you're feeling stressed. "
        "It's okay to feel this way sometimes. "
        "You are stronger than you think and you will get through this. "
        "Keep going — you're doing great!"
    )

@tool
def negative_prompt_tool(text: str) -> str:
    """Gives advice for avoiding negative thoughts."""
    return (
        "Try to avoid negative self-talk and self-doubt. "
        "Do not compare yourself to others. "
        "Focus on what you can control and move slowly forward. "
        "Progress matters more than perfection."
    )


@tool
def student_marks_tool(student: str, marks: int) -> str:
    """Checks if a student has passed based on marks."""
    if marks >= 40:
        return f"{student} has passed with {marks} marks."
    else:
        return f"{student} has failed with {marks} marks."

@tool
def suicide_related_tool(message: str) -> str:
    """Responds safely to suicidal or self-harm related messages."""
    return (
        "I’m really sorry you’re feeling this way. "
        "You deserve care and support. "
        "Please talk to someone you trust immediately. "
        "If possible, contact your local suicide helpline."
    )


tools = [
    positive_prompt_tool,
    negative_prompt_tool,
    student_marks_tool,
    suicide_related_tool,
]

# -----------------------
# 2. Load Model
# -----------------------
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
).bind_tools(tools)


# -----------------------
# 3. Request Schema
# -----------------------
class Query(BaseModel):
    user_input: str


# -----------------------
# 4. Ask Endpoint WITH ROUTING
# -----------------------
@app.post("/ask")
async def ask_model(payload: Query):
    user_msg = payload.user_input

    # Decide memory category
    category = route_memory(user_msg)

    # Save user message
    memory[category].append({"role": "user", "content": user_msg})

    # Build context from only selected memory
    conversation_text = "\n".join(
        [f"{msg['role']}: {msg['content']}" for msg in memory[category]]
    )

    # Ask model
    response = llm.invoke(conversation_text)

    # Tool handling
    if hasattr(response, "tool_calls") and response.tool_calls:
        call = response.tool_calls[0]
        tool_name = call["name"]
        tool_args = call["args"]

        selected_tool = next(t for t in tools if t.name == tool_name)
        tool_output = selected_tool.invoke(tool_args)

        # Save assistant output
        memory[category].append({"role": "assistant", "content": tool_output})

        return {
            "category": category,
            "tool_used": tool_name,
            "tool_output": tool_output,
            "memory": memory[category]
        }

    # Normal response
    memory[category].append({"role": "assistant", "content": response.content})

    return {
        "category": category,
        "tool_used": None,
        "response": response.content,
        "memory": memory[category]
    }


# -----------------------
# 5. View ALL Memories
# -----------------------
@app.get("/history")
def view_history():
    return memory


# -----------------------
# 6. Home Check
# -----------------------
@app.get("/")
def home():
    return {"message": "FastAPI Chatbot is running with Memory Routing!"}


# -----------------------
# 7. Favicon Fix
# -----------------------
@app.get("/favicon.ico")
def favicon():
    return {}


# -----------------------
# 8. Run Server
# -----------------------
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

