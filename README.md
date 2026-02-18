# AI Type Chatbot (Python + LangChain + Ollama)

A ready-to-run local chatbot project built with:
- Python
- LangChain
- Ollama (local model, no OpenAI API key required)

The app runs in your terminal, keeps conversation history during the session, and supports quick commands like `clear` and `exit`.

## Why Ollama
- Fully local inference
- No OpenAI billing
- No cloud API key needed for chat

## Project structure

```text
AI Type/
+- chatbot.py
+- requirements.txt
+- .env.example
+- README.md
```

## 1) Install Ollama

Download and install Ollama:
- https://ollama.com/download

After install, make sure the Ollama service is running.

## 2) Pull a local model

Example (default model used by this project):

```bash
ollama pull llama3.2:3b
```

You can use another model if you prefer.

## 3) Create virtual environment

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4) Install Python dependencies

```bash
pip install -r requirements.txt
```

## 5) Configure local model settings

Copy `.env.example` to `.env`:

```env
OLLAMA_MODEL=llama3.2:3b
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_TEMPERATURE=0.7
```

## 6) Run chatbot

```bash
python chatbot.py
```

You can then chat in terminal:
- Type any message to talk with AI
- Type `clear` to reset current session memory
- Type `exit` to quit

## Example

```text
You: explain langchain in simple terms
AI: LangChain is a framework that helps you build AI apps...
```

## Troubleshooting

1. `Connection error` / cannot reach Ollama
- Ensure Ollama app/service is running
- Verify base URL in `.env` (default is `http://localhost:11434`)

2. Model not found
- Pull the model first: `ollama pull llama3.2:3b`
- Or update `OLLAMA_MODEL` in `.env`

3. Module import errors
- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

## What I prepared
- Local chatbot app with in-session memory
- Environment-based Ollama configuration
- Default local model: `llama3.2:3b`
- Ready-to-run dependency list
- Git ignore for Python + `.env`
