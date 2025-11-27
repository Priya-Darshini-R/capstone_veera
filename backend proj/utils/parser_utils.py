import re
import json

def extract_json(text: str):
    """
    Extracts valid JSON from any LLM response.
    Handles markdown fences, extra text, and noisy output.
    Returns a Python dict if successful, otherwise None.
    """
    if not isinstance(text, str):
        return None

    # Remove markdown ```json fences
    cleaned = text.replace("```json", "").replace("```", "").strip()

    # Try direct JSON
    try:
        return json.loads(cleaned)
    except:
        pass

    # Try extracting between first { and last }
    try:
        start = cleaned.index("{")
        end = cleaned.rindex("}") + 1
        json_str = cleaned[start:end]
        return json.loads(json_str)
    except:
        return None
