# LearnMate AI

LearnMate AI is an AI-powered learning assistant I built to help students learn in a more personal and interactive way.

The idea is simple: instead of treating an AI assistant as a tool that only answers one question at a time, LearnMate keeps track of relevant conversation history so it can provide more consistent and personalized help as the student continues learning.

I built it with Python, FastAPI, LangGraph, LangChain, Groq, and SQLite.

## What LearnMate Can Do

LearnMate is designed to support students across different subjects and learning needs.

It can help students:

* Understand new concepts and topics
* Break difficult subjects into simpler explanations
* Get step-by-step guidance
* Work through programming and technical problems
* Get code examples and explanations
* Debug and understand errors
* Practice with exercises and questions
* Work through projects
* Review previous conversations and build on what they have already learned
* Get a more personalized learning experience based on their goals and level

The assistant can be used for a wide range of learning areas, with particular focus during development on Python, Data Analysis, Artificial Intelligence, Machine Learning, and Software Development.

## How It Works

The application uses FastAPI for the backend and LangGraph to manage the conversation flow.

A simplified view of the system looks like this:

```text
Student
   |
   v
FastAPI
   |
   v
LangGraph
   |
   +---- Conversation Memory
   |
   v
Groq LLM
   |
   v
LearnMate Response
```

When a student sends a message, FastAPI receives the request and passes it to the LangGraph workflow.

LangGraph manages the conversation and allows LearnMate to use relevant previous information when generating a response.

SQLite is used to store the conversation state through LangGraph's checkpointer.

When conversations become longer, LearnMate can summarize older messages while keeping the important information available for future responses. This helps maintain useful context without keeping the entire conversation in the active message history.

## Main Features

* AI-powered learning assistance
* Persistent conversation memory
* Conversation summarization
* Personalized responses
* Step-by-step explanations
* Code examples
* Programming and technical problem solving
* Debugging assistance
* Practice and project guidance
* SQLite-based conversation storage
* FastAPI backend
* Simple web interface

## Technologies Used

The main technologies used in this project are:

* Python
* FastAPI
* LangGraph
* LangChain
* Groq
* SQLite
* Jinja2
* Pydantic
* Uvicorn

## Project Structure

```text
learnmate-ai/
│
├── app/
│   ├── main.py
│   ├── graph.py
│   └── prompt.py
│
├── templates/
│   └── index.html
│
├── memory/
│
├── .env
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

### Main Files

`app/main.py`

Handles the FastAPI application, routes, requests, and responses.

`app/graph.py`

Contains the LangGraph workflow, LLM interaction, conversation summarization, and persistent memory.

`app/prompt.py`

Contains the system instructions that guide LearnMate's behavior, teaching style, and response formatting.

`templates/index.html`

Contains the web interface for interacting with LearnMate.

`run.py`

Starts the FastAPI application using Uvicorn.

`requirements.txt`

Contains the Python dependencies required to run the project.

## Getting Started

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd learnmate-ai
```

### 2. Create a Virtual Environment

On Windows PowerShell:

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install the Dependencies

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install the project dependencies:

```powershell
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

The `.env` file should not be committed to GitHub.

### 5. Run the Application

Start the application with:

```powershell
python run.py
```

Once the server starts, open the application in your browser:

```text
http://127.0.0.1:8000
```

## Health Check

LearnMate also provides a health-check endpoint:

```text
http://127.0.0.1:8000/health
```

A successful response should look like:

```json
{
    "status": "healthy",
    "application": "LearnMate AI"
}
```

## Persistent Conversation Memory

One of the main features of LearnMate is persistent conversation memory.

The application uses LangGraph's SQLite checkpointer to maintain conversation state.

Each conversation can use a `thread_id`, which allows different conversations to maintain separate histories.

For example, a student might start a conversation with:

```text
My name is Adepoju and I am learning Python and Machine Learning.
```

Later, the student can ask:

```text
What is my name and what am I learning?
```

LearnMate can use the information from the previous conversation when generating its response.

The application also includes conversation summarization. When the conversation becomes sufficiently long, older messages can be summarized so that important information is retained while the active conversation remains manageable.

## Example Interaction

A student could ask:

```text
Explain Python functions to me like I am a beginner.
```

LearnMate can provide a simple explanation and example.

The student could then continue with:

```text
Give me a small exercise to practice.
```

And later:

```text
I tried the exercise but my code is giving me an error.
```

Because the conversation is maintained, LearnMate can use the context of the previous discussion when helping with the problem.

## Why I Built It

I wanted to build something that goes beyond simply connecting a language model to a chat interface.

The main goal was to understand how an AI application can maintain conversation state, remember useful information, summarize older conversations, and provide a more consistent learning experience.

Building LearnMate also gave me practical experience working with:

* LLM integration
* LangGraph workflows
* LangChain
* Persistent conversation memory
* SQLite
* FastAPI
* API development
* Environment management
* Prompt design
* Web application development

## Security

API keys and local application data should not be committed to version control.

The project uses a `.gitignore` file to exclude sensitive and unnecessary files such as:

```text
.env
.venv/
__pycache__/
memory/*.db
```

Always keep your API keys private.

## Future Improvements

There are several areas I would like to explore as LearnMate develops:

* User authentication
* Individual learning profiles
* Learning progress tracking
* Personalized learning plans
* Quizzes and assessments
* Document-based learning
* Retrieval-Augmented Generation
* Streaming responses
* Improved conversation management
* Cloud deployment
* Support for additional learning resources

## Author

**Adepoju Yusuf**

LearnMate AI is a project I built while exploring practical ways to combine AI, software development, and personalized learning.
