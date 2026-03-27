import aiml

# Create kernel
kernel = aiml.Kernel()

# Load AIML file
kernel.learn("basic.aiml")

print("Bot is ready! Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "bye":
        print("Bot: Goodbye!")
        break
    
    response = kernel.respond(user_input.upper())
    print("Bot:", response)