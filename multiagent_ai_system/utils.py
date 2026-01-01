import json
import re

def normalize_llm_output(output):
    """
    Normalize LLM output to a string.
    Handles:
    - str
    - list (Gemini message parts)
    - dict
    """
    if output is None:
        return ""

    if isinstance(output, str):
        return output

    if isinstance(output, list):
        # Gemini often returns list of message parts
        texts = []
        for item in output:
            if isinstance(item, dict) and "text" in item:
                texts.append(item["text"])
            elif isinstance(item, str):
                texts.append(item)
        return "\n".join(texts)

    if isinstance(output, dict):
        return json.dumps(output)

    return str(output)


def safe_json_parse(output):
    """
    Safely parse JSON from LLM output.
    Never raises JSONDecodeError.
    """
    text = normalize_llm_output(output)

    if not text or not text.strip():
        return {}

    # Attempt direct JSON parse
    try:
        return json.loads(text)
    except Exception:
        pass

    # Attempt to extract JSON block
    try:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except Exception:
        pass

    return {}
