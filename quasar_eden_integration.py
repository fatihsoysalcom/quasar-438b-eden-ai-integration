import os
import json
import urllib.request
import urllib.error

# Quasar 438B integration via Eden AI API example
# Demonstrates how to send a text generation request to the Eden AI API endpoint.

EDEN_AI_API_URL = "https://api.edenai.run/v2/text/generation"

def generate_with_quasar(prompt: str, api_key: str) -> dict:
    """
    Sends a text generation request targeting the Quasar 438B model via Eden AI.
    """
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # Payload specifying providers and the Quasar model configuration
    payload = {
        "providers": "quasar",  # or the specific provider routing for Quasar 438B
        "text": prompt,
        "temperature": 0.2,
        "max_tokens": 250
    }
    
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(EDEN_AI_API_URL, data=data, headers=headers, method="POST")
    
    try:
        with urllib.request.urlopen(req) as response:
            response_body = response.read().decode("utf-8")
            return json.loads(response_body)
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code} - {e.reason}")
        error_body = e.read().decode("utf-8")
        print(f"Details: {error_body}")
        raise

if __name__ == "__main__":
    # Retrieve API key from environment variable
    api_key = os.environ.get("EDEN_AI_API_KEY", "YOUR_EDEN_AI_API_KEY")
    
    if api_key == "YOUR_EDEN_AI_API_KEY":
        print("Please set your EDEN_AI_API_KEY environment variable before running.")
    
    sample_prompt = "Explain the advantages of large language models like Quasar 438B in technical workflows."
    print(sending prompt to Eden AI: f"{sample_prompt}")
    
    # Demonstration execution
    try:
        result = generate_with_quasar(sample_prompt, api_key)
        print("\n--- API Response ---")
        print(json.dumps(result, indent=2))
    except Exception as ex:
        print(f"Execution failed: {ex}")
