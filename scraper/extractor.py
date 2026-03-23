import re 

def extract_contacts(html):
    if html is None:
        return [],[]
    
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+"
    email = re.findall(email_pattern,html)
    emails = list(set(email))

    phone_pattern = r"\+?\d[\d\s\-]{8,}\d"
    raw_phones = re.findall(phone_pattern,html)

    clean_phones = []

    for phone in raw_phones:
        cleaned = phone.replace(" ", "").replace("-", "")

        # Remove +
        if cleaned.startswith("+"):
            cleaned = cleaned[1:]

        # Remove leading 0
        if cleaned.startswith("0"):
            cleaned = cleaned[1:]

        # Keep only digits
        if not cleaned.isdigit():
            continue

        # Handle country code
        if cleaned.startswith("91") and len(cleaned) == 12:
            cleaned = cleaned[2:]

        # Now must be exactly 10 digits
        if len(cleaned) != 10:
            continue

        # Must start with 6,7,8,9 (Indian mobile rule)
        if cleaned[0] not in ["6", "7", "8", "9"]:
            continue

        # Remove fake repeating numbers
        if len(set(cleaned)) == 1:
            continue

        clean_phones.append(cleaned)

    clean_phones = list(set(clean_phones))
    return emails,clean_phones
