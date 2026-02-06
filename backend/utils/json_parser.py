
import json

def parse_llm_output(llm_output):
    try:
        return json.loads(llm_output)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON returned by LLM")
