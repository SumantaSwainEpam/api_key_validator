import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai


def check_gemini_api_key():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ GEMINI_API_KEY environment variable not found.")
        return
    try:
        genai.configure(api_key=api_key)
        # Try listing models as a lightweight check
        models = list(genai.list_models())
        print("✅ Gemini API key is valid!")
        print(f"Available models count: {len(models)}")
    except Exception as e:
        print(f"❌ Invalid Gemini API key or error: {e}")

def test_gemini_agent():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ GEMINI_API_KEY environment variable not found.")
        return
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.0-flash")
        response = model.generate_content("What is the capital of France?")
        print("Agent response:", response.text)
    except Exception as e:
        print(f"❌ Agent test failed: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test_gemini_agent()
    else:
        check_gemini_api_key()
    print("\nTesting Gemini agent...")
    test_gemini_agent()
