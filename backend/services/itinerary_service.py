from services.prompt_builder import build_prompt
from services.llm_service import call_llm
from utils.json_parser import parse_llm_output


def generate_itinerary(data):
    print("🚀 Module 2A received:", data)

    prompt = build_prompt(
        destination=data["destination"],
        days=data["days"],
        budget=data["budget"]
    )

    llm_output = call_llm(prompt)
    itinerary = parse_llm_output(llm_output)

    return itinerary
