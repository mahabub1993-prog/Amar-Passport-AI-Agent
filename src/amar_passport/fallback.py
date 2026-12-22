"""Local knowledge-base fallback."""

from .database import PASSPORT_DB


def get_passport_data(external_data=None):
    """Use external data when supplied; otherwise use the local assignment DB.

    This module demonstrates the fallback selection. It does not perform live
    scraping of the Bangladesh e-Passport website.
    """
    if external_data is not None:
        return external_data, "External data"
    return PASSPORT_DB, "Local database fallback"
