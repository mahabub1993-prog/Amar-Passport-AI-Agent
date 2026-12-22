"""Applicant eligibility and policy evaluation."""

from .applicant import validate_applicant_input
from .database import PASSPORT_DB


def evaluate_policy(applicant):
    validate_applicant_input(applicant)
    age = applicant["age"]
    policy = PASSPORT_DB["policy"]

    if age < policy["minor_age_limit"]:
        allowed = [policy["minor_validity"]]
        category = "Minor"
        identification = "English Birth Registration and Parent/Guardian NID"
    elif age > 65:
        allowed = policy["over_65_validities"]
        category = "Applicant over 65"
        identification = "NID Card (confirm individual document requirements)"
    else:
        allowed = policy["adult_validities"]
        category = "Adult"
        identification = (
            "NID Card" if applicant["has_nid"]
            else "Identification document needs manual verification"
        )

    is_valid = applicant["requested_validity"] in allowed
    return {
        "applicant_category": category,
        "age": age,
        "requested_validity": applicant["requested_validity"],
        "allowed_validities": allowed,
        "identification_requirement": identification,
        "eligibility": "VALID" if is_valid else "INVALID",
        "reason": (
            "Requested validity is permitted by the configured policy."
            if is_valid
            else f"Requested validity is not permitted. Allowed options: {allowed}."
        ),
    }
