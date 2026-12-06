# ==========================================
# RESQAI EMERGENCY CLASSIFIER
# Rule-based keyword classification
# ==========================================

CATEGORIES = {
    "Flood": [
        "flood",
        "flooding",
        "water level rising",
        "water rising",
        "water entered",
        "heavy rain",
        "rainfall",
        "overflow",
        "flash flood"
    ],

    "Fire": [
        "fire",
        "burning",
        "flames",
        "smoke",
        "blaze",
        "wildfire",
        "house fire"
    ],

    "Medical": [
        "medical",
        "injured",
        "injury",
        "ambulance",
        "unconscious",
        "hospital",
        "bleeding",
        "heart attack",
        "breathing difficulty"
    ],

    "Accident": [
        "accident",
        "crash",
        "collision",
        "vehicle accident",
        "road accident",
        "car accident",
        "motorcycle accident"
    ],

    "Earthquake": [
        "earthquake",
        "tremor",
        "seismic activity",
        "building collapsed",
        "earthquake damage"
    ],

    "Rescue": [
        "trapped",
        "stranded",
        "rescue",
        "stuck",
        "missing person",
        "people missing",
        "people trapped"
    ],

    "Severe Weather": [
        "windstorm",
        "wind storm",
        "cyclone",
        "hurricane",
        "tornado",
        "storm",
        "severe weather",
        "strong winds",
        "high winds",
        "gale force winds",
        "dust storm",
        "thunderstorm",
        "hailstorm"
    ]
}


def classify_emergency(text):
    """
    Classify an emergency using keyword matching.

    Returns the category with the highest keyword score.
    Returns General Emergency if no category matches.
    """

    text = str(text or "").lower()

    scores = {}

    for category, keywords in CATEGORIES.items():
        score = 0

        for keyword in keywords:
            if keyword in text:
                score += 1

        scores[category] = score

    best_category = max(
        scores,
        key=scores.get
    )

    if scores[best_category] == 0:
        return "General Emergency"

    return best_category