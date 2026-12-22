"""Assignment test suite."""

from .applicant import prepare_applicant
from .documents import get_required_documents
from .fallback import get_passport_data
from .fees import calculate_passport_fee
from .policy import evaluate_policy
from .processing import generate_bilingual_report, safe_applicant_processing


def run_tests():
    applicant = prepare_applicant()

    policy_cases = [
        (17, 5, "VALID"), (17, 10, "INVALID"),
        (28, 5, "VALID"), (28, 10, "VALID"),
        (66, 5, "VALID"), (66, 10, "VALID"),
    ]
    for age, validity, expected in policy_cases:
        case = applicant.copy()
        case["age"] = age
        case["requested_validity"] = validity
        assert evaluate_policy(case)["eligibility"] == expected

    fee_cases = [
        (48, 5, "regular", 4025),
        (48, 10, "express", 8050),
        (64, 5, "super_express", 12075),
        (64, 10, "express", 10350),
    ]
    for pages, years, delivery, expected in fee_cases:
        assert calculate_passport_fee(pages, years, delivery)["total_fee_bdt"] == expected

    minor_docs = get_required_documents(15, "student", False)
    government_docs = get_required_documents(30, "government", False)
    private_docs = get_required_documents(30, "private", False)
    name_change_docs = get_required_documents(30, "private", True)
    assert "English Birth Registration" in minor_docs
    assert "Parent/Guardian NID" in minor_docs
    assert "GO (Government Order)" in government_docs
    assert "NOC (No Objection Certificate)" in government_docs
    assert "Profession Proof" in private_docs
    assert "Marriage Certificate (if applicable)" in name_change_docs

    bad_minor = prepare_applicant({
        "name": "Test Minor", "age": 15, "profession": "student",
        "employment_description": "Student", "requested_validity": 10,
        "pages": 48, "urgency": "normal", "name_changed": False, "has_nid": False,
    })
    result = safe_applicant_processing(bad_minor)
    assert result["status"] == "INVALID"
    assert result["fee_approval"] == "NOT APPROVED" and result["fee"] is None

    bad_cases = []
    for key, value in [("age", -1), ("pages", 32), ("urgency", "emergency")]:
        case = applicant.copy()
        case[key] = value
        bad_cases.append(safe_applicant_processing(case))
    assert all(x["status"] == "ERROR" and x["fee"] is None for x in bad_cases)

    fallback_data, source = get_passport_data()
    assert source == "Local database fallback"
    assert fallback_data["fees_2026"]["64_pages"]["10_years"]["express"] == 10350

    reports = generate_bilingual_report(applicant)
    assert "FINAL PASSPORT READINESS REPORT" in reports["english"]
    assert "চূড়ান্ত পাসপোর্ট প্রস্তুতি প্রতিবেদন" in reports["bangla"]

    print("PASS | Policy tests")
    print("PASS | Fee tests")
    print("PASS | Document checklist tests")
    print("PASS | Invalid minor safety test")
    print("PASS | Input validation and error handling")
    print("PASS | Local database fallback test")
    print("PASS | English and Bangla report tests")
    print("ALL ASSIGNMENT TESTS PASSED.")


if __name__ == "__main__":
    run_tests()
