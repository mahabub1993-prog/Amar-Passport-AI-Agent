"""Local knowledge base for the Amar Passport AI Agent.

The fee values are the assignment's supplied 2026 values. The project treats
these values as VAT-inclusive, as configured in the original notebook.
Verify current official fees and rules before real-world use.
"""

PASSPORT_DB = {
    "fees_2026": {
        "48_pages": {
            "5_years": {"regular": 4025, "express": 6325, "super_express": 8625},
            "10_years": {"regular": 5750, "express": 8050, "super_express": 10350},
        },
        "64_pages": {
            "5_years": {"regular": 6325, "express": 8625, "super_express": 12075},
            "10_years": {"regular": 8050, "express": 10350, "super_express": 13800},
        },
    },
    "policy": {
        "minor_age_limit": 18,
        "minor_validity": 5,
        "adult_validities": [5, 10],
        "over_65_validities": [5, 10],
    },
    "required_docs": {
        "adult": ["NID Card", "Application Summary", "Payment Slip"],
        "minor_under_18": [
            "English Birth Registration",
            "Parent/Guardian NID",
            "3R Photo",
        ],
        "government_staff": [
            "GO (Government Order)",
            "NOC (No Objection Certificate)",
        ],
        "private_employee": ["Profession Proof"],
        "name_change": ["Marriage Certificate (if applicable)"],
    },
    "vat": {"rate_percent": 15, "included_in_database_fees": True},
}

URGENCY_TO_DELIVERY = {
    "normal": "regular",
    "urgent": "express",
    "very_urgent": "super_express",
}
