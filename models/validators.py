import re

DATE_PATTERN = r"^\d{4}-\d{2}-\d{2}$"


def require_text(value, field):
    value = str(value).strip()
    if not value:
        raise ValueError(f"{field} cannot be empty.")
    return value