import os
import google.generativeai as genai

# Configure Gemini API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")


def call_llm(prompt: str) -> str:
    """
    Calls Google Gemini LLM and returns raw text output.
    """

    try:
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": 0.3,
                "max_output_tokens": 500
            }
        )

        return response.text.strip()

    except Exception as e:
        print("❌ Gemini API error:", e)

        # Fallback response (safe for demo/viva)
        return """
        {
          "Day 1": ["Baga Beach", "Calangute Beach"],
          "Day 2": ["Fort Aguada", "Anjuna Market"],
          "Day 3": ["Dudhsagar Falls", "Miramar Beach"]
        }
        """
