import re

# Chatbot responses
responses = {
    "greeting": "Hello! Welcome to our Customer Support Chatbot.",
    "hours": "Our business hours are 9 AM to 6 PM, Monday to Saturday.",
    "price": "Our product prices start from Rs. 500.",
    "return": "You can return a product within 7 days of purchase.",
    "thanks": "You're welcome! Have a nice day!",
    "help": "I can help with business hours, product prices and returns."
}

print("=" * 45)
print("       CUSTOMER SUPPORT CHATBOT")
print("=" * 45)
print("Type 'bye', 'exit' or 'quit' to stop.")
print("Type 'help' to see available services.")

while True:
    user_input = input("\nYou: ").lower().strip()

    if user_input in ["bye", "exit", "quit"]:
        print("Bot: Thank you for visiting. Goodbye!")
        break

    elif re.search(r"\b(hello|hi|hey)\b", user_input):
        print("Bot:", responses["greeting"])

    elif re.search(r"\b(hours|timing|open|close)\b", user_input):
        print("Bot:", responses["hours"])

    elif re.search(r"\b(price|cost|product)\b", user_input):
        print("Bot:", responses["price"])

    elif re.search(r"\b(return|refund|exchange)\b", user_input):
        print("Bot:", responses["return"])

    elif re.search(r"\b(thanks|thank you)\b", user_input):
        print("Bot:", responses["thanks"])

    elif "help" in user_input:
        print("Bot:", responses["help"])

    else:
        print("Bot: Sorry, I didn't understand. Please try another question.")