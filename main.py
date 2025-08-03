from dotenv import load_dotenv
import os
from groq import Groq  # Groq's official SDK

# Load environment variables from .env file
load_dotenv()

# Set API key from environment variable
groq_api_key = os.getenv("GROQ_API_KEY")

# Initialize Groq client
client = Groq(api_key=groq_api_key)

# Function to get a reply from Groq Chat API
def quickmine_reply(prompt):
    response = client.chat.completions.create(
        model="llama3-70b-8192",  # Groq's available model
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content.strip()

# Chat loop
while True:
    user_input = input("Ask QuickMine something (or type 'exit'): ")
    if user_input.lower() == "exit":
        break
    answer = quickmine_reply(user_input)
    print("QuickMine:", answer)