"""Passport fee lookup."""

from .database import PASSPORT_DB


def calculate_passport_fee(pages, validity, delivery):
    if pages not in (48, 64):
        raise ValueError("Pages must be 48 or 64.")
    if validity not in (5, 10):
        raise ValueError("Validity must be 5 or 10 years.")
    if delivery not in ("regular", "express", "super_express"):
        raise ValueError("Invalid delivery category.")

    amount = PASSPORT_DB["fees_2026"][f"{pages}_pages"][f"{validity}_years"][delivery]
    return {
        "pages": pages,
        "validity_years": validity,
        "delivery": delivery,
        "base_database_fee_bdt": amount,
        "vat_rate_percent": PASSPORT_DB["vat"]["rate_percent"],
        "vat_included": PASSPORT_DB["vat"]["included_in_database_fees"],
        "total_fee_bdt": amount,
    }
