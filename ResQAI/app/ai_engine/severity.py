# ==========================================
# RESQAI SEVERITY AND PRIORITY ENGINE
# ==========================================

CRITICAL_KEYWORDS = [
    "trapped",
    "stranded",
    "multiple families",
    "many people injured",
    "unconscious",
    "life threatening",
    "life-threatening",
    "severely injured",
    "critical condition",
    "immediate danger",
    "people buried",
    "building collapsed",
    "people missing",
    "urgent rescue"
]


HIGH_KEYWORDS = [
    "injured",
    "injury",
    "fire",
    "flood",
    "accident",
    "ambulance",
    "hospital",
    "rescue",
    "heavy rain",
    "windstorm",
    "cyclone",
    "hurricane",
    "tornado",
    "strong winds",
    "high winds",
    "severe weather",
    "thunderstorm",
    "bridge damaged",
    "road blocked",
    "building damaged"
]


MEDIUM_KEYWORDS = [
    "damage",
    "damaged",
    "blocked",
    "minor",
    "water",
    "smoke",
    "storm",
    "rain",
    "power outage",
    "electricity outage",
    "fallen tree",
    "property damage"
]


def calculate_severity(text):
    """
    Estimate severity using emergency keywords.

    This is a rule-based estimate, not a real-world
    emergency assessment.
    """

    text = str(text or "").lower()

    # Critical indicators take precedence.
    if any(
        keyword in text
        for keyword in CRITICAL_KEYWORDS
    ):
        return "Critical"

    # High-priority indicators.
    if any(
        keyword in text
        for keyword in HIGH_KEYWORDS
    ):
        return "High"

    # Medium-priority indicators.
    if any(
        keyword in text
        for keyword in MEDIUM_KEYWORDS
    ):
        return "Medium"

    return "Low"


def calculate_priority(severity):
    """
    Convert severity into a numeric priority score.
    These scores are application-defined values,
    not probabilities.
    """

    scores = {
        "Critical": 95,
        "High": 75,
        "Medium": 50,
        "Low": 25
    }

    return scores.get(
        str(severity or "").title(),
        25
    )