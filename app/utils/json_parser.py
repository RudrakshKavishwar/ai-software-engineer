import json
import re


def extract_json(text: str) -> dict:
    """
    Extract JSON from Gemini response.
    """

    # Remove markdown code blocks if present
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    text = text.strip()

    return json.loads(text)