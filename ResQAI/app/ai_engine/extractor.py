import re


def extract_people_count(text):

    patterns = [
        r"(\d+)\s+(?:people|persons|families|students|victims)",
        r"(\d+)\s+(?:people are|persons are)"
    ]

    for pattern in patterns:

        match = re.search(
            pattern,
            text.lower()
        )

        if match:
            return int(match.group(1))

    return None


def extract_emergency_information(text):

    people_count = extract_people_count(text)

    return {
        "people_affected": people_count
    }