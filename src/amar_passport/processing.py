"""Deterministic safety processing and bilingual readiness report."""

from .applicant import validate_applicant_input
from .database import URGENCY_TO_DELIVERY
from .documents import get_required_documents
from .fees import calculate_passport_fee
from .policy import evaluate_policy


def safe_applicant_processing(applicant):
    try:
        validate_applicant_input(applicant)
        policy_result = evaluate_policy(applicant)

        if policy_result["eligibility"] != "VALID":
            return {
                "status": "INVALID",
                "message": policy_result["reason"],
                "fee_approval": "NOT APPROVED",
                "fee": None,
                "policy": policy_result,
            }

        delivery = URGENCY_TO_DELIVERY[applicant["urgency"]]
        fee_result = calculate_passport_fee(
            applicant["pages"], applicant["requested_validity"], delivery
        )
        return {
            "status": "VALID",
            "message": policy_result["reason"],
            "fee_approval": "APPROVED",
            "fee": fee_result["total_fee_bdt"],
            "policy": policy_result,
            "fee_details": fee_result,
        }
    except ValueError as error:
        return {
            "status": "ERROR",
            "message": str(error),
            "fee_approval": "NOT APPROVED",
            "fee": None,
        }
    except Exception as error:
        return {
            "status": "ERROR",
            "message": f"Unexpected processing error: {type(error).__name__}",
            "fee_approval": "NOT APPROVED",
            "fee": None,
        }


def generate_bilingual_report(applicant):
    processing = safe_applicant_processing(applicant)

    if processing["status"] != "VALID":
        return {
            "english": (
                "| Field | Result |\\n|---|---|\\n"
                f"| Applicant | {applicant.get('name', 'Unknown')} |\\n"
                f"| Eligibility | {processing['status']} |\\n"
                f"| Reason | {processing['message']} |\\n"
                "| Fee Approval | NOT APPROVED |\\n| Fee | Not calculated |"
            ),
            "bangla": (
                "| বিষয় | ফলাফল |\\n|---|---|\\n"
                f"| আবেদনকারী | {applicant.get('name', 'অজানা')} |\\n"
                f"| যোগ্যতা | {processing['status']} |\\n"
                f"| কারণ | {processing['message']} |\\n"
                "| ফি অনুমোদন | অনুমোদিত নয় |\\n| ফি | হিসাব করা হয়নি |"
            ),
        }

    policy = processing["policy"]
    fee = processing["fee_details"]
    documents = get_required_documents(
        applicant["age"], applicant["profession"], applicant["name_changed"]
    )
    delivery_labels = {
        "regular": "Regular", "express": "Express", "super_express": "Super Express"
    }
    bangla_delivery = {
        "regular": "রেগুলার", "express": "এক্সপ্রেস", "super_express": "সুপার এক্সপ্রেস"
    }

    english_rows = [
        ("Applicant Name", applicant["name"]),
        ("Age", applicant["age"]),
        ("Profession", applicant["employment_description"]),
        ("Residence", applicant["residence"]),
        ("Applicant Category", policy["applicant_category"]),
        ("Requested Validity", f'{applicant["requested_validity"]} years'),
        ("Eligibility", policy["eligibility"]),
        ("Passport Pages", applicant["pages"]),
        ("Urgency", applicant["urgency"].replace("_", " ").title()),
        ("Delivery Type", delivery_labels[fee["delivery"]]),
        ("Fee Approval", processing["fee_approval"]),
        ("Total Fee", f'BDT {fee["total_fee_bdt"]:,}'),
        ("VAT", "15% included in database fee; no extra VAT added"),
        ("Required Documents", "; ".join(documents)),
    ]
    bangla_rows = [
        ("আবেদনকারীর নাম", applicant["name"]),
        ("বয়স", f'{applicant["age"]} বছর'),
        ("পেশা", applicant["employment_description"]),
        ("বাসস্থান", applicant["residence"]),
        ("আবেদনকারীর শ্রেণি", policy["applicant_category"]),
        ("অনুরোধকৃত মেয়াদ", f'{applicant["requested_validity"]} বছর'),
        ("যোগ্যতা", "যোগ্য"),
        ("পাসপোর্ট পৃষ্ঠা", applicant["pages"]),
        ("জরুরিতা", applicant["urgency"]),
        ("ডেলিভারি ধরন", bangla_delivery[fee["delivery"]]),
        ("ফি অনুমোদন", "অনুমোদিত"),
        ("মোট ফি", f'BDT {fee["total_fee_bdt"]:,}'),
        ("ভ্যাট", "১৫% ভ্যাট ডেটাবেসের ফিতে অন্তর্ভুক্ত; অতিরিক্ত ভ্যাট যোগ হয়নি"),
        ("প্রয়োজনীয় কাগজপত্র", "; ".join(documents)),
    ]

    english = (
        "## FINAL PASSPORT READINESS REPORT\\n\\n"
        "| Field | Result |\\n|---|---|\\n"
        + "\\n".join(f"| {key} | {value} |" for key, value in english_rows)
        + "\\n\\n**Note:** This educational report uses the supplied local policy and fee database. "
          "Confirm current requirements with the official passport authority before applying."
    )
    bangla = (
        "## চূড়ান্ত পাসপোর্ট প্রস্তুতি প্রতিবেদন\\n\\n"
        "| বিষয় | ফলাফল |\\n|---|---|\\n"
        + "\\n".join(f"| {key} | {value} |" for key, value in bangla_rows)
        + "\\n\\n**দ্রষ্টব্য:** এই শিক্ষামূলক প্রতিবেদনটি সরবরাহকৃত স্থানীয় Policy ও Fee Database-এর ভিত্তিতে তৈরি। "
          "আবেদনের আগে সরকারি কর্তৃপক্ষের কাছ থেকে সর্বশেষ তথ্য যাচাই করুন।"
    )
    return {"english": english, "bangla": bangla}
