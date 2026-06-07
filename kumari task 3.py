# Advanced Rule-Based Chatbot

def chatbot():
    print("🤖 Smart Chatbot")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thanks for asking!")

        elif user == "what is your name":
            print("Bot: I am a Python Chatbot.")

        elif user == "who created you":
            print("Bot: I was created using Python programming.")

        elif user == "what can you do":
            print("Bot: I can chat, answer simple questions, and tell jokes.")

        elif user == "tell me a joke":
            print("Bot: Why did the computer go to the doctor? Because it had a virus!")

        elif user == "good morning":
            print("Bot: Good morning! Have a great day.")

        elif user == "good afternoon":
            print("Bot: Good afternoon!")

        elif user == "good night":
            print("Bot: Good night! Sweet dreams.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "what is python":
            print("Bot: Python is a popular programming language.")

        elif user == "what is ai":
            print("Bot: AI stands for Artificial Intelligence.")

        elif user == "time":
            from datetime import datetime
            print("Bot: Current time is", datetime.now().strftime("%H:%M:%S"))

        elif user == "date":
            from datetime import date
            print("Bot: Today's date is", date.today())

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run chatbot
chatbot()
