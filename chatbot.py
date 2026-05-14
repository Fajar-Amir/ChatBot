import string

def rule_based_chatbot():
    # 1. KNOWLEDGE BASE: Dictionary with 5+ intents
    # Keys are keywords to look for in user input
    responses = {
        "hello": "Hello! I am your DecodeLabs assistant. How can I help you today?",
        "hi": "Hi there! Ready to build some logic engines?",
        "status": "All systems are operational. My deterministic guardrails are active.",
        "project": "We are currently working on Project 1: The Rule-Based AI Chatbot.",
        "help": "You can ask me about my 'status', the current 'project', or say 'bye' to exit.",
        "who are you": "I am a Rule-Based AI, the foundational skeleton for intelligent interfaces."
    }

    print("--- DecodeLabs Logic Engine Started ---")
    print("(Type 'exit' or 'bye' to stop the simulation)")

    # 2. INPUT LOOP: Continuous 'while' cycle
    while True:
        # 3. SANITIZATION: Handle case, whitespace, and punctuation
        raw_input = input("\nYou: ")
        
        # Remove punctuation and convert to lowercase
        clean_input = raw_input.lower().translate(str.maketrans('', '', string.punctuation)).strip()

        # Handle empty input
        if not clean_input:
            continue

        # 5. EXIT STRATEGY: Clean break command
        if clean_input in ['exit', 'bye', 'quit']:
            print("Chatbot: Shutting down. Great work today, Engineer!")
            break

        # 4. MATCHING LOGIC: Check for keywords in the input
        reply = None
        for keyword, response in responses.items():
            if keyword in clean_input:
                reply = response
                break
        
        # Fallback for unknowns
        if not reply:
            reply = "I do not understand that command. Please try 'help'."
        
        print(f"Chatbot: {reply}")

if __name__ == "__main__":
    rule_based_chatbot()