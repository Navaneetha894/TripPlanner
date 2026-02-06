from datetime import datetime, date



class ValidationError(Exception):
    pass


def validate_city(value, field_name):
    if not value or not isinstance(value, str):
        raise ValidationError(f"{field_name} must be a non-empty string")


def validate_dates(start_date, end_date):
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d").date()
        end = datetime.strptime(end_date, "%Y-%m-%d").date()
    except ValueError:
        raise ValidationError("Dates must be in YYYY-MM-DD format")

    if start < date.today():
        raise ValidationError("start_date must be a future date")

    if end <= start:
        raise ValidationError("end_date must be after start_date")

    return start, end


def validate_budget(budget):
    if not isinstance(budget, int):
        raise ValidationError("budget must be an integer")

    if budget <= 0:
        raise ValidationError("budget must be greater than 0")


def validate_preferences(preferences):
    if preferences is None:
        return []

    if not isinstance(preferences, list):
        raise ValidationError("preferences must be a list")

    for pref in preferences:
        if not isinstance(pref, str):
            raise ValidationError("each preference must be a string")

    return preferences


def validate_itinerary_request(data):
    required_fields = [
        "source",
        "destination",
        "start_date",
        "end_date",
        "budget"
    ]

    for field in required_fields:
        if field not in data:
            raise ValidationError(f"Missing required field: {field}")

    validate_city(data["source"], "source")
    validate_city(data["destination"], "destination")

    start_date, end_date = validate_dates(
        data["start_date"],
        data["end_date"]
    )

    validate_budget(data["budget"])
    preferences = validate_preferences(data.get("preferences"))

    return {
        "source": data["source"],
        "destination": data["destination"],
        "start_date": start_date,
        "end_date": end_date,
        "budget": data["budget"],
        "preferences": preferences
    }
