import os
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from openai import AzureOpenAI

# -------------------------------------------------
# Load environment variables (robust path handling)
# -------------------------------------------------
ENV_PATH = Path(__file__).resolve().parents[2] / "config" / ".env"
load_dotenv(dotenv_path=ENV_PATH)

# -------------------------------------------------
# Azure OpenAI client
# -------------------------------------------------
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2024-02-15-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

# -------------------------------------------------
# Load system prompt and schema
# -------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent  # src/ai

with open(BASE_DIR / "system_prompt.txt", "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()

with open(BASE_DIR / "schema.txt", "r", encoding="utf-8") as f:
    SCHEMA = f.read()

# -------------------------------------------------
# Output validation guard
# -------------------------------------------------
def validate_output(data: dict) -> bool:
    required_keys = {"themes", "complaints", "recommendations"}
    if not isinstance(data, dict):
        return False
    if not required_keys.issubset(data.keys()):
        return False
    if not all(isinstance(data[k], list) for k in required_keys):
        return False
    return True

# -------------------------------------------------
# AI analysis with retry safety
# -------------------------------------------------
def analyze_feedback(feedback_text: str, retries: int = 1) -> dict:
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

    # Token usage (for cost analysis)
    usage = response.usage
    print("Prompt tokens:", usage.prompt_tokens)
    print("Completion tokens:", usage.completion_tokens)
    print("Total tokens:", usage.total_tokens)

    try:
        parsed = json.loads(response.choices[0].message.content)
        if validate_output(parsed):
            return parsed
        raise ValueError("Schema validation failed")
    except Exception:
        if retries > 0:
            return analyze_feedback(feedback_text, retries - 1)
        return {
            "themes": [],
            "complaints": [],
            "recommendations": []
        }

# -------------------------------------------------
# Single-input execution (assignment mode)
# -------------------------------------------------
if __name__ == "__main__":
    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    input_dir = PROJECT_ROOT / "data" / "input"
    output_dir = PROJECT_ROOT / "data" / "output" / "ai"

    output_dir.mkdir(parents=True, exist_ok=True)

    for input_file in input_dir.glob("*.txt"):
        print(f"Processing AI input: {input_file.name}")

        with open(input_file, "r", encoding="utf-8") as f:
            feedback = f.read()

        start = time.time()
        result = analyze_feedback(feedback)
        end = time.time()

        output_file = output_dir / f"{input_file.stem}_ai.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)

        print(f"Saved → {output_file.name}")
        print(f"AI processing time: {end - start:.3f} seconds\n")

    print("AI batch processing completed.")
