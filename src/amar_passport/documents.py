"""Applicant-specific document checklist."""

from .database import PASSPORT_DB


def get_required_documents(age, profession="private", name_changed=False):
    if type(age) is not int or not 0 <= age <= 120:
        raise ValueError("Age must be an integer between 0 and 120.")

    profession_key = profession.strip().lower()
    if age < PASSPORT_DB["policy"]["minor_age_limit"]:
        documents = list(PASSPORT_DB["required_docs"]["minor_under_18"])
    else:
        documents = list(PASSPORT_DB["required_docs"]["adult"])

    if profession_key in ("government", "government employee", "govt"):
        documents.extend(PASSPORT_DB["required_docs"]["government_staff"])
    elif profession_key in ("private", "private employee", "private sector"):
        documents.extend(PASSPORT_DB["required_docs"]["private_employee"])

    if name_changed:
        documents.extend(PASSPORT_DB["required_docs"]["name_change"])

    return list(dict.fromkeys(documents))
