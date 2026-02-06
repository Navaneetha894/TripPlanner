from flask import Blueprint, request, jsonify
from utils.validators import validate_itinerary_request, ValidationError
from services.itinerary_service import generate_itinerary

itinerary_bp = Blueprint("itinerary", __name__)


@itinerary_bp.route("/generate-itinerary", methods=["POST"])
def generate_itinerary_route():
    try:
        data = request.get_json()
        print("📥 Raw request data:", data)

        validated_data = validate_itinerary_request(data)
        print("✅ Validated data:", validated_data)

        # ✅ IMPORTANT: +1 day (inclusive dates)
        days = (validated_data["end_date"] - validated_data["start_date"]).days + 1

        # ✅ TRANSFORM Module 1 → Module 2A
        llm_input = {
            "destination": validated_data["destination"],
            "days": days,
            "budget": validated_data["budget"]
        }

        itinerary = generate_itinerary(llm_input)

        return jsonify({
            "status": "success",
            "itinerary": itinerary
        }), 200

    except ValidationError as ve:
        return jsonify({
            "status": "error",
            "message": str(ve)
        }), 400
