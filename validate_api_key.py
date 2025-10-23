import os
import sys
import requests
from dotenv import load_dotenv

def validate_api_key(endpoint_url, header_name="Authorization", method="GET"):
    # Load environment variables from .env file
    load_dotenv()

    # Get API key from .env
    api_key = os.getenv("API_KEY")

    if not api_key:
        print("❌ API_KEY not found in .env file.")
        return

    headers = {header_name: api_key}

    try:
        response = requests.request(method, endpoint_url, headers=headers, timeout=10)

        if response.status_code == 200:
            print(f"✅ API key is valid! Response code: {response.status_code}")
        else:
            print(f"❌ API key may be invalid. Response code: {response.status_code}")
            print(f"Response: {response.text}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Network or connection error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_api_key.py <endpoint_url> [header_name] [method]")
        sys.exit(1)

    endpoint_url = sys.argv[1]
    header_name = sys.argv[2] if len(sys.argv) > 2 else "Authorization"
    method = sys.argv[3] if len(sys.argv) > 3 else "GET"

    validate_api_key(endpoint_url, header_name, method)
