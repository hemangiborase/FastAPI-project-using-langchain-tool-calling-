# 🧠 FastAPI Chatbot with Memory Routing

## 📖 Overview
This project is a chatbot built with **FastAPI** and **LangChain** that routes user messages into different memory categories (`emotion`, `study`, `safety`, `general`).  
It integrates with **OpenAI models** and custom tools to provide supportive, study-related, and safety-aware responses.  
A simple **HTML/JS frontend** is included to interact with the chatbot.

## 🏗️ Architecture
![Architecture Diagram](Architecture.png)
🔹 User
The person interacting with the chatbot via the frontend.

Types messages like “I’m feeling stressed” or “I got 35 marks.”

🔹 Frontend (index.html)
A simple HTML/JS interface that sends user input to the backend via POST /ask.

Displays bot responses and allows clearing the chat.

🔹 Backend (Tool Calling)
Built with FastAPI.

Receives user input and routes it through the system.

Core logic includes:

Memory Routing: Categorizes messages into emotion, study, safety, or general.

LangChain LLM: Uses OpenAI to decide whether to respond directly or invoke a tool.

🔹 Memory
Stores conversation history per category.

Helps maintain context for each type of conversation.

Accessible via GET /history.

🔹 History Endpoint
Lets you view all stored messages across categories.

Useful for debugging or reviewing past interactions.

🔹 Language Model (LLM)
Powered by LangChain + OpenAI (gpt-4o-mini).

Bound to tools using .bind_tools(tools).

Decides whether a tool should be called based on the conversation.

🔹 Tools
Custom functions that perform specific tasks:

Positive Prompt Tool: Encourages and uplifts the user.

Negative Prompt Tool: Offers advice to avoid negative thinking.

Student Marks Tool: Evaluates pass/fail based on marks.

Suicide Related Tool: Responds safely to self-harm messages.

🔁 Flow Summary
User sends a message.

Frontend sends it to /ask.

Backend routes it to the correct memory category.

LLM processes the message and may call a tool.

Tool executes and returns a response.

Response is saved in memory and sent back to the frontend.
⚙️ Installation
Clone the repository:

bash
git clone <repo-url>
cd project-folder
Install dependencies:

bash
pip install -r requirements.txt
Set up environment variables (e.g., OPENAI_API_KEY in .env).

🚀 Running the Project
Backend (FastAPI)
bash
uvicorn main:app --reload
Runs on http://127.0.0.1:8000.

Frontend
Open index.html in your browser. It connects to the backend via http://127.0.0.1:8000/ask.

📡 API Endpoints
POST /ask → Send user input, get chatbot response.

GET /history → Retrieve all stored memory conversations.

GET / → Health check endpoint.

GET /favicon.ico → Favicon fix.

✨ Features
Memory Routing: Categorizes messages into emotion, study, safety, or general.

Custom Tools: Positive/negative prompts, student marks evaluation, suicide-related safe response.

Frontend UI: Lightweight HTML/JS chat interface.

CORS Enabled: Allows frontend to connect seamlessly.

Tested with Postman & Browser: Verified API and UI functionality.
