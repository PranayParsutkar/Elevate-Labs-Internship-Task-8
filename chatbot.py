def chatbot():
    print("Hello! I’m your simple chatbot. Type 'bye' anytime to exit.")
    
    while True:
        # Take user input and convert to lowercase
        user_input = input("You: ").lower().strip()
        
        # Greetings
        if user_input in ["hi", "hello", "hey"]:
            print("Bot: Hello! How can I help you today?")
        
        # Asking name
        elif "name" in user_input:
            print("Bot: I’m a simple chatbot built using Python if-else!")
        
        # Asking about well-being
        elif "how are you" in user_input:
            print("Bot: I’m doing great, thanks for asking! How about you?")
        
        # Farewell
        elif user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a nice day ")
            break
        
        # Default response
        else:
            print("Bot: Sorry, I didn’t understand that. Can you rephrase?")

if __name__ == "__main__":
 chatbot()