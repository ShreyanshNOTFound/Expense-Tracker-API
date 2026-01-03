# importing modules
import re

# a function to validate date
def date_validator(date: str) -> str:
        pattern = r"^\d{1,4}([\- ])\d{1,2}\1\d{1,4}$"
        if not re.match(pattern, date):
            raise ValueError("Date must use '-' or space as separator")
        return date.strip().replace(" ", "-")