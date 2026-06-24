def basic_chatbot():
    print("=== BASIC CHATBOT ===")
    print("Chatbot: Hello! I am a basic rule-based chatbot. Type 'bye' to exit.")
    
    while True:
    
        user_input = input("\nYou: ").lower().strip()
        
        
        if user_input == "bye" or user_input == "exit":
            print("Chatbot: Goodbye! Have a great day ahead! 👋")
            break
            
        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hey there! How can I help you today? 😊")
            
        elif "how are you" in user_input:
            print("Chatbot: I'm just a computer program, but I am doing fantastic! How about you?")
            
        elif "your name" in user_input:
            print("Chatbot: I am CodeAlpha Basic Chatbot, built using Python!")
            
        elif "python" in user_input:
            print("Chatbot: Python is an amazing programming language! Are you working on a project?")
            
        else:
            print("Chatbot: Interesting! I'm still learning. Can you tell me more about that?")


basic_chatbot()
