# --- Task 4: Basic Chatbot ---

def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.")
    while True:
        user_input = input("You: ").lower()

        if user_input in ["hello", "hi"]:
            print("Bot: Hi there! 😊")
        elif user_input in ["how are you", "how r u"]:
            print("Bot: I'm fine, thanks! What about you?")
        elif user_input in ["i'm fine", "i am fine", "good"]:
            print("Bot: Glad to hear that! 😄")
        elif user_input in ["bye", "goodbye"]:
            print("Bot: Goodbye! 👋 Have a nice day!")
            break
        else:
            print("Bot: Sorry, I didn’t understand that.")

chatbot()
