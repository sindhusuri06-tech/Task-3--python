import random

# Predefined responses
greetings = ["hi", "hello", "hey"]
goodbyes = ["bye", "exit", "quit"]

responses = {
    "name": "I am an AI Chatbot.",
    "help": "I can answer simple questions.",
    "python": "Python is a programming language.",
    "internship": "This chatbot is made for internship task.",
    "creator": "I was created by Sindhu."
}


def get_reply(message):

    message = message.lower()

    # Greeting
    if message in greetings:
        return "Hello! How can I help you?"

    # Goodbye
    if message in goodbyes:
        return "Goodbye! Have a nice day."

    # Check keywords
    for key in responses:
        if key in message:
            return responses[key]

    # Default reply
    return "Sorry, I did not understand that."


def chatbot():

    print("🤖 AI Chatbot Started")
    print("Type 'exit' to stop\n")

    while True:

        user = input("You: ")

        if user.lower() in goodbyes:
            print("Bot: Goodbye!")
            break

        reply = get_reply(user)
        print("Bot:", reply)


# Run chatbot
if __name__ == "__main__":
    chatbot()
