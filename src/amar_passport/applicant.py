"""Applicant example profile and input validation."""

from .database import URGENCY_TO_DELIVERY


DEFAULT_APPLICANT = {
    "name": "Example Applicant",
    "age": 24,
    "profession": "private",
    "employment_description": "Private sector employee",
    "urgency": "urgent",
    "requested_validity": 10,
    "pages": 64,
    "name_changed": False,
    "has_nid": True,
    "residence": "Dhaka",
    "travel_reason": "Business trip in two weeks",
}


def prepare_applicant(overrides=None):
    """Return a fresh applicant dictionary with delivery derived from urgency."""
    applicant = DEFAULT_APPLICANT.copy()
    if overrides:
        applicant.update(overrides)
    urgency = applicant.get("urgency")
    if urgency in URGENCY_TO_DELIVERY:
        applicant["delivery"] = URGENCY_TO_DELIVERY[urgency]
    return applicant


def validate_applicant_input(applicant):
    required_fields = [
        "name", "age", "profession", "urgency",
        "requested_validity", "pages", "name_changed", "has_nid",
    ]
    missing = [field for field in required_fields if field not in applicant]
    if missing:
        raise ValueError(f"Missing required fields: {missing}")

    if not isinstance(applicant["name"], str) or not applicant["name"].strip():
        raise ValueError("Applicant name must be a non-empty string.")
    if type(applicant["age"]) is not int or not 0 <= applicant["age"] <= 120:
        raise ValueError("Age must be an integer between 0 and 120.")
    if applicant["requested_validity"] not in (5, 10):
        raise ValueError("Requested validity must be 5 or 10 years.")
    if applicant["pages"] not in (48, 64):
        raise ValueError("Passport page count must be 48 or 64.")
    if applicant["urgency"] not in URGENCY_TO_DELIVERY:
        raise ValueError("Urgency must be normal, urgent, or very_urgent.")
    if not isinstance(applicant["profession"], str) or not applicant["profession"].strip():
        raise ValueError("Profession must be a non-empty string.")
    if not isinstance(applicant["name_changed"], bool):
        raise ValueError("name_changed must be True or False.")
    if not isinstance(applicant["has_nid"], bool):
        raise ValueError("has_nid must be True or False.")
    return True
