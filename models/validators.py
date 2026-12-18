import re

DATE_PATTERN = r"^\d{4}-\d{2}-\d{2}$"


def require_text(value, field):
    value = str(value).strip()
    if not value:
        raise ValueError(f"{field} cannot be empty.")
    return value

def require_date(value):
    value = str(value).strip()

    if not re.match(DATE_PATTERN, value):
        raise ValueError("Date must be in the format YYYY-MM-DD.")
    year, month, day = value.split("-")

    if not (1 <= int(month) <= 12 and 1 <= int(day) <= 31):
        raise ValueError("Date has an invalid month or day.")
    return value
