import requests
import json
from skills.apps import open_app, close_app

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

SYSTEM_PROMPT = """
You are MACAIA (Mac AI Assistant with System Control).

If the user asks to open an app:
{
  "action": "open_app",
  "app_name": "AppName"
}

If the user asks to close an app:
{
  "action": "close_app",
  "app_name": "AppName"
}

Do NOT add explanation.
Respond ONLY with valid JSON for actions.
If normal conversation, respond normally.
"""

def ask_ollama(prompt):
    full_prompt = SYSTEM_PROMPT + "\nUser: " + prompt

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": full_prompt,
            "stream": False
        },
        timeout=120,
    )

    if response.status_code == 200:
        return response.json()["response"].strip()
    else:
        return f"Error: {response.text}"

def extract_json(text):
    start = text.find("{")
    end = text.rfind("}") + 1

    if start != -1 and end > start:
        try:
            return json.loads(text[start:end])
        except json.JSONDecodeError:
            return None
    return None

def main():
    print("MACAIA is running. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        reply = ask_ollama(user_input)
        action_data = extract_json(reply)

        if action_data:
            action = action_data.get("action")
            app_name = action_data.get("app_name")

            if action == "open_app":
                result = open_app(app_name)
                print(f"\nMACAIA: {result}\n")

            elif action == "close_app":
                result = close_app(app_name)
                print(f"\nMACAIA: {result}\n")

            else:
                print(f"\nMACAIA: {reply}\n")

        else:
            print(f"\nMACAIA: {reply}\n")

if __name__ == "__main__":
    main()