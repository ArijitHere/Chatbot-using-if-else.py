# Smarter Rule-Based Chatbot

from datetime import datetime

print("ChatBot: Hello! I'm your friendly chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    if "bye" in user_input:
        print("ChatBot: Goodbye! Have a great day!")
        break

    elif "hello" in user_input or "hi" in user_input:
        print("ChatBot: Hello there! How can I help you today?")
    
    elif "your name" in user_input:
        print("ChatBot: I'm SmartBot, your virtual assistant!")
    
    elif "how are you" in user_input:
        print("ChatBot: I'm just code, but thanks for asking! How about you?")
    
    elif "time" in user_input or "clock" in user_input:
        now = datetime.now().strftime("%H:%M:%S")
        print(f"ChatBot: The current time is {now}")
    
    elif "date" in user_input or "day" in user_input:
        today = datetime.now().strftime("%A, %d %B %Y")
        print(f"ChatBot: Today's date is {today}")
    
    elif "help" in user_input:
        print("ChatBot: I can tell you the time, date, greet you, or share my name. Try asking!")
    
    else:
        print("ChatBot: Hmm, I don't quite understand that. Can you rephrase?")
