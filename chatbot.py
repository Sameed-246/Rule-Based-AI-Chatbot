print("====================================")
print("      🤖 RULE-BASED AI CHATBOT")
print("====================================")
print("Bot: Hello! I am your AI Chatbot.")
print("Bot: Type 'bye', 'exit', or 'quit' to end the chat.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        print("Bot: Hello! How can I help you?")

    elif user_input == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user_input == "what is your name":
        print("Bot: My name is AI Bot.")

    elif user_input == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user_input == "what can you do":
        print("Bot: I can answer predefined questions using rule-based logic.")

    elif user_input == "who created you":
        print("Bot: I was created as a Rule-Based AI Chatbot project.")

    elif user_input in ["thank you", "thanks"]:
        print("Bot: You're welcome! 😊")

    elif user_input in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a great day! 👋")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
        print("Bot: Please try asking something else.")