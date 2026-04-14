from google import genai

# IMPORTANT: Replace with your actual API key
API_KEY = "AIzaSyBNZbCyFwHPm0hI1kItxp6hJV3o_AN4FTM"

# Initialize the client
client = genai.Client(api_key=API_KEY)

# Use gemini-2.5-flash-lite for the highest free tier quota (1000 RPD)
# Alternatively, use "gemini-2.0-flash-lite" for 1500 RPD (legacy model)
chat = client.chats.create(model="gemini-2.5-flash-lite")

print("=" * 50)
print("Gemini Chatbot (using gemini-2.5-flash-lite)")
print("Type 'quit', 'exit', or 'bye' to end the conversation")
print("=" * 50)

while True:
    user_input = input("\nYou: ")
    
    if user_input.lower() in ["quit", "exit", "bye"]:
        print("\nBot: Goodbye! Have a great day! 👋")
        break
    
    if not user_input.strip():
        print("Bot: Please enter a message.")
        continue
    
    try:
        response = chat.send_message(user_input)
        print(f"\nBot: {response.text}")
    except Exception as e:
        error_msg = str(e)
        if "API key not valid" in error_msg:
            print("Bot: Your API key is invalid. Please check it.")
            break
        elif "429" in error_msg:
            print("Bot: You've hit the daily limit. Please try again tomorrow.")
            break
        elif "503" in error_msg:
            print("Bot: Server is busy. Please try again in a moment.")
        else:
            print(f"Bot: Error - {error_msg}")