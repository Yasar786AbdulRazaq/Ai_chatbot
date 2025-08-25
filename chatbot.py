
def chat():
    print("Hello! I'm a simple chatbot. You can type 'quit' to exit.")
    while True:
        user_input = input("You: ").lower()
        if user_input == 'quit':
            print("Goodbye!")
            break
        elif 'hello' in user_input or 'hi' in user_input:
            print("Chatbot: Hi there!")
        elif 'how are you' in user_input:
            print("Chatbot: I'm doing great, thank you for asking!")
        elif 'your name' in user_input:
            print("Chatbot: I don't have a name. I'm just a chatbot.")
        elif 'help' in user_input:
            print("Chatbot: I can answer simple greetings and tell you about myself.")
        else:
            print("Chatbot: I'm sorry, I don't understand that.")

if __name__ == "__main__":
    chat()


