import os
from typing import List

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama


def build_model() -> ChatOllama:
    load_dotenv()

    model_name = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    temperature = float(os.getenv("OLLAMA_TEMPERATURE", "0.7"))
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    return ChatOllama(
        model=model_name,
        temperature=temperature,
        base_url=base_url,
    )


def main() -> None:
    print("AI Type Chatbot (LangChain + Ollama)")
    print("Type 'exit' to quit, 'clear' to reset chat history.\n")

    llm = build_model()

    history: List = [
        SystemMessage(
            content=(
                "You are a helpful AI assistant. Answer clearly and briefly by default, "
                "and ask follow-up questions when the user's request is ambiguous."
            )
        )
    ]

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        if user_input.lower() == "clear":
            history = [history[0]]
            print("Conversation history cleared.\n")
            continue

        history.append(HumanMessage(content=user_input))

        try:
            response = llm.invoke(history)
        except Exception as exc:
            print(f"Error: {exc}\n")
            history.pop()
            continue

        history.append(AIMessage(content=response.content))
        print(f"AI: {response.content}\n")


if __name__ == "__main__":
    main()
