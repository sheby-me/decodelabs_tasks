print("=" * 50)
print("      Rule-Based AI Chatbot")
print("=" * 50)
print("Type 'exit' or 'bye' to end the chat.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user == "what is your name":
        print("Bot: I am a Rule-Based AI Chatbot.")

    elif user == "who made you":
        print("Bot: I was created using Python and if-else rules.")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions.")

    elif user == "help":
        print("Bot: Try asking me:")
        print("- Hello")
        print("- How are you")
        print("- What is your name")
        print("- What can you do")

    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day.")
        break

    else:
        print("Bot: Sorry, I don't understand that. Please ask another question.")