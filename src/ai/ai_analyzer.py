import os
import json
import time
from openai import AzureOpenAI
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[2] / "config" / ".env"
load_dotenv(dotenv_path=env_path)

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2024-02-15-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

BASE_DIR = Path(__file__).resolve().parent  # src/ai

with open(BASE_DIR / "system_prompt.txt", "r") as f:
    SYSTEM_PROMPT = f.read()

with open(BASE_DIR / "schema.txt", "r") as f:
    SCHEMA = f.read()

def validate_output(data: dict) -> bool:
    required_keys = {"themes", "complaints", "recommendations"}
    if not isinstance(data, dict):
        return False
    if not required_keys.issubset(data.keys()):
        return False
    if not all(isinstance(data[k], list) for k in required_keys):
        return False
    return True


def analyze_feedback(feedback_text: str):
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT + "\n\nSchema:\n" + SCHEMA
            },
            {
                "role": "user",
                "content": feedback_text
            }
        ],
    )

    usage = response.usage
    print("Prompt tokens:", usage.prompt_tokens)
    print("Completion tokens:", usage.completion_tokens)
    print("Total tokens:", usage.total_tokens)

    return json.loads(response.choices[0].message.content)

if __name__ == "__main__":
    with open("../../data/input/input.txt", "r") as f:
        feedback = f.read()

    start = time.time()

    result = analyze_feedback(feedback)

    end = time.time()

    with open("../../data/output/ai_output.json", "w") as f:
        json.dump(result, f, indent=2)

    print("AI insight extraction completed successfully.")
    print(f"AI processing time: {end - start:.3f} seconds")
