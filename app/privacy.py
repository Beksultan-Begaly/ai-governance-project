import re


def mask_pii(text: str) -> str:
    email_pattern = r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}"
    phone_pattern = r"(?<!\w)\+?\d(?:[\s().-]*\d){8,14}(?!\w)"

    text = re.sub(email_pattern, "[EMAIL]", text)
    text = re.sub(phone_pattern, "[PHONE]", text)

    return text