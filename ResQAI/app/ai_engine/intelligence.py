# ==========================================
# RESQAI INCIDENT INTELLIGENCE
# ==========================================

import re


# ------------------------------------------
# EXTRACT AFFECTED PEOPLE
# ------------------------------------------

def extract_people(text):
    """
    Extract a number associated with people,
    families, victims, students or children.
    """

    text = str(text or "").lower()

    patterns = [
        r"\b(\d[\d,]*)\s+"
        r"(?:people|persons|families|victims|"
        r"students|children|individuals)\b",

        r"\b(\d[\d,]*)\s+"
        r"(?:people|persons)\s+"
        r"(?:are|were)\s+"
        r"(?:affected|stranded|injured|trapped)\b"
    ]

    for pattern in patterns:
        match = re.search(pattern, text)

        if match:
            number_text = match.group(1).replace(",", "")

            try:
                return int(number_text)
            except ValueError:
                continue

    return 0


# ------------------------------------------
# DETECT ASSISTANCE REQUIREMENTS
# ------------------------------------------

def detect_requirements(text):
    text = str(text or "").lower()

    requirements = {
        "Medical": [
            "medical",
            "doctor",
            "hospital",
            "injured",
            "ambulance",
            "unconscious",
            "bleeding"
        ],

        "Rescue": [
            "rescue",
            "trapped",
            "stranded",
            "evacuate",
            "stuck",
            "missing person"
        ],

        "Food": [
            "food",
            "ration",
            "hungry",
            "food supplies"
        ],

        "Water": [
            "water",
            "drinking water",
            "clean water",
            "water supply"
        ],

        "Shelter": [
            "shelter",
            "tent",
            "homeless",
            "temporary accommodation"
        ],

        "Fire Response": [
            "fire",
            "burning",
            "firefighter",
            "flames",
            "wildfire"
        ],

        "Weather Response": [
            "windstorm",
            "cyclone",
            "hurricane",
            "tornado",
            "storm",
            "strong winds",
            "severe weather",
            "thunderstorm"
        ],

        "Infrastructure Assessment": [
            "building damaged",
            "building collapsed",
            "bridge damaged",
            "road blocked",
            "structural damage"
        ]
    }

    detected = []

    for requirement, keywords in requirements.items():
        if any(keyword in text for keyword in keywords):
            detected.append(requirement)

    return detected


# ------------------------------------------
# DETECT RISK FACTORS
# ------------------------------------------

def detect_risks(text):
    text = str(text or "").lower()

    risk_keywords = {
        "Flooding": [
            "flood",
            "flooding",
            "water level",
            "heavy rain",
            "water rising",
            "overflow",
            "flash flood"
        ],

        "Medical Emergency": [
            "injured",
            "medical",
            "unconscious",
            "hospital",
            "bleeding",
            "ambulance"
        ],

        "Fire": [
            "fire",
            "burning",
            "smoke",
            "flames",
            "wildfire"
        ],

        "Trapped People": [
            "trapped",
            "stranded",
            "stuck",
            "people buried"
        ],

        "Infrastructure Damage": [
            "building collapsed",
            "building damaged",
            "structural damage",
            "road blocked",
            "bridge damaged",
            "infrastructure damage",
            "several buildings damaged"
        ],

        "Severe Weather": [
            "windstorm",
            "wind storm",
            "storm",
            "cyclone",
            "hurricane",
            "tornado",
            "heavy rain",
            "strong winds",
            "high winds",
            "thunderstorm",
            "dust storm",
            "severe weather",
            "hailstorm"
        ],

        "Transport Disruption": [
            "road blocked",
            "traffic blocked",
            "bridge closed",
            "roads damaged"
        ],

        "Power Disruption": [
            "power outage",
            "electricity outage",
            "power lines damaged",
            "electricity failure"
        ]
    }

    detected = []

    for risk, keywords in risk_keywords.items():
        if any(keyword in text for keyword in keywords):
            detected.append(risk)

    return detected


# ------------------------------------------
# EXTRACT RECOGNIZED KEYWORDS
# ------------------------------------------

def extract_keywords(text):
    text = str(text or "").lower()

    keyword_groups = [
        "flood",
        "flooding",
        "fire",
        "accident",
        "medical",
        "injured",
        "rescue",
        "trapped",
        "stranded",
        "rain",
        "storm",
        "windstorm",
        "cyclone",
        "hurricane",
        "tornado",
        "strong winds",
        "earthquake",
        "building",
        "road",
        "hospital",
        "ambulance",
        "smoke",
        "evacuate",
        "shelter",
        "power outage",
        "bridge damaged",
        "water rising"
    ]

    found = []

    for keyword in keyword_groups:
        if keyword in text:
            found.append(keyword.title())

    return found