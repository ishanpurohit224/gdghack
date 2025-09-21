import os
from dotenv import load_dotenv

load_dotenv()

tavily_key = os.getenv("TAVILY_API_KEY")

if tavily_key:
    print("\nSUCCESS: Successfully loaded the Tavily API key from your .env file.")
    print(f"The key starts with: {tavily_key[:8]}...\n")
else:
    print("\nERROR: Could not load the Tavily API key.")
    print("Please double-check your .env file.")
    print("1. Is the file named EXACTLY '.env'?")
    print("2. Is the variable name EXACTLY 'TAVILY_API_KEY'?\n")
