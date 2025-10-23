import os
from dotenv import load_dotenv
from openai import OpenAI
from openai import (
    AuthenticationError,
    APIConnectionError,
    APIError,
    RateLimitError
)

def check_openai_api_key():
    # Load environment variables from .env file
    load_dotenv()
    
    # Get API key from environment variable
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("❌ OPENAI_API_KEY environment variable not found.")
        return

    # Initialize client
    client = OpenAI(api_key=api_key)

    try:
        # Make a lightweight API call to test key validity
        models = client.models.list()
        print("✅ OpenAI API key is valid!")
        print(f"Available models count: {len(models.data)}")

    except AuthenticationError:
        print("❌ Invalid OpenAI API key. Please check your key and try again.")
    except APIConnectionError:
        print("⚠️ Network connection error. Check your internet connection.")
    except RateLimitError:
        print("⚠️ Rate limit exceeded. Try again later.")
    except APIError as e:
        print(f"⚠️ API Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    
        
def test_openai_agent():
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ OPENAI_API_KEY environment variable not found.")
        return
    client = OpenAI(api_key=api_key)
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "What is the capital of France?"}
            ]
        )
        print("Agent response:", response.choices[0].message.content)
    except Exception as e:
        print(f"❌ Agent test failed: {e}")

if __name__ == "__main__":
    check_openai_api_key()
    print("\nTesting agent...")
    check_openai_api_key()
