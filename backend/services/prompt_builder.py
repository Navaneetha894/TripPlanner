
def build_prompt(destination, days, budget):
    return f"""
You are a travel itinerary generator.

Destination: {destination}
Number of days: {days}
Budget: {budget} INR

Rules:
- Generate a day-wise itinerary
- Each day must have 2 to 4 tourist places
- Use ONLY place names
- Do NOT add descriptions
- Output MUST be valid JSON

Format:
{{
  "Day 1": ["Place A", "Place B"],
  "Day 2": ["Place C", "Place D"]
}}
"""
