def chatbot_reply(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye! Have a nice day!"
    elif user_input == "what is your name":
        return "I am a simple chatbot."
    else:
        return "Sorry, I don't understand that."


print("----- BASIC CHATBOT -----")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ")
    reply = chatbot_reply(user)
    print("Bot:", reply)

    if user.lower() == "bye":
        break