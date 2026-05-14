# Rule-Based AI Chatbot

A simple, deterministic AI chatbot built with Python. This project serves as a foundational logic engine, demonstrating basic input sanitization, keyword matching, and a continuous feedback loop.

## Features

- **Knowledge Base**: Uses a dictionary-based approach to map user keywords to specific responses.
- **Input Sanitization**: Automatically handles case sensitivity, whitespace, and punctuation to improve matching accuracy.
- **Continuous Loop**: Keeps the conversation going until an exit command is received.
- **Exit Commands**: Supports 'exit', 'bye', and 'quit' to gracefully shut down.

## Prerequisites

- Python 3.x

## How to Run

1. Open your terminal or command prompt.
2. Navigate to the project directory.
3. Run the following command:

```bash
python chatbot.py
```

## Example Interaction

```text
--- DecodeLabs Logic Engine Started ---
(Type 'exit' or 'bye' to stop the simulation)

You: hello
Chatbot: Hello! I am your DecodeLabs assistant. How can I help you today?

You: What is the status?
Chatbot: All systems are operational. My deterministic guardrails are active.

You: bye
Chatbot: Shutting down. Great work today, Engineer!
```
