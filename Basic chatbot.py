def get_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in ["hello", "hi", "hey"]:
        return "Hi there! How can I help you today?"

    if "how are you" in user_input:
        return "I'm fine, thanks! How about you?"

    if user_input in ["good", "great", "fine", "i am good", "i am fine", "not bad", "doing well"]:
        return "Glad to hear that!"

    if "your name" in user_input:
        return "I'm a simple chatbot built with Python."

    if "what can you do" in user_input or "help" in user_input:
        return "You can ask me things like 'hello', 'how are you' or say 'bye' to exit."

    if "thank" in user_input:
        return "You're welcome!"

    if user_input in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a great day."

    return "Sorry, I didn't understand that. Try asking something else."

def start_chat():
    print("Chatbot: Hi! Type 'bye' anytime to end the chat.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Chatbot:", response)

        if user_input.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break

if __name__ == "__main__":
    start_chat()