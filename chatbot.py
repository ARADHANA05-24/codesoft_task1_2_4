# Simple Rule Based AI Chatbot


def chatbot_response(message):

    message = message.lower()


    if message == "hello" or message == "hi":
        return "Hello! How can I help you?"


    elif "name" in message:
        return "My name is RuleBot 🤖"


    elif "how are you" in message:
        return "I am fine. Thanks for asking!"


    elif "python" in message:
        return "Python is a programming language used in AI and development."


    elif "ai" in message:
        return "AI means Artificial Intelligence. It helps machines think and learn."


    elif "study" in message:
        return "Keep practicing daily. Consistency is the key."


    elif message == "bye":
        return "Goodbye! 👋"


    else:
        return "Sorry, I don't understand that."


print("🤖 RuleBot Started")
print("Type bye to exit")


while True:

    user = input("\nYou: ")

    reply = chatbot_response(user)

    print("Bot:", reply)

    if user == "bye":
        break