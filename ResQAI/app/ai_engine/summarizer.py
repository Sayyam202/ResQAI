# ==========================================
# RESQAI INCIDENT SUMMARIZER
# ==========================================

def generate_summary(
    category,
    severity,
    location,
    description
):
    """
    Generate a concise incident summary using
    the category, severity, location and description.
    """

    category_text = str(
        category or "General Emergency"
    ).strip()

    severity_text = str(
        severity or "Unknown"
    ).strip()

    location_text = str(
        location or "Location not provided"
    ).strip()

    description_text = " ".join(
        str(description or "").split()
    ).strip()

    if description_text:
        summary = (
            f"A {severity_text.lower()} priority "
            f"{category_text.lower()} incident has been "
            f"reported at {location_text}. "
            f"Reported details: {description_text}"
        )
    else:
        summary = (
            f"A {severity_text.lower()} priority "
            f"{category_text.lower()} incident has been "
            f"reported at {location_text}. "
            f"Further information is needed to assess "
            f"the situation."
        )

    return summary