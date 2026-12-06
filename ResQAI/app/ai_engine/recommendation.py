# ==========================================
# RESQAI RESPONSE RECOMMENDATION ENGINE
# ==========================================

def generate_recommendation(
    category,
    severity,
    requirements,
    risk_factors
):
    """
    Generate suggested response teams and actions
    from the detected category, severity and risks.
    """

    def convert_to_text(value):
        if isinstance(value, (list, tuple, set)):
            return " ".join(
                str(item) for item in value
            ).lower()

        return str(value or "").lower()

    category_text = str(category or "").lower()
    severity_text = str(severity or "").lower()

    requirements_text = convert_to_text(requirements)
    risks_text = convert_to_text(risk_factors)

    teams = []
    actions = []

    # --------------------------------------
    # CATEGORY-BASED RESPONSE
    # --------------------------------------

    if "flood" in category_text:
        teams.extend([
            "Flood Rescue Team",
            "Emergency Response Team"
        ])

        actions.extend([
            "Assess affected areas and identify immediate hazards.",
            "Coordinate safe evacuation when required.",
            "Check access to safe shelter and essential supplies."
        ])

    elif "fire" in category_text:
        teams.extend([
            "Fire & Rescue Team",
            "Emergency Response Team"
        ])

        actions.extend([
            "Maintain a safe distance from the fire area.",
            "Coordinate evacuation with trained responders.",
            "Request emergency fire services when necessary."
        ])

    elif "medical" in category_text:
        teams.extend([
            "Medical Response Team",
            "Emergency Response Team"
        ])

        actions.extend([
            "Prioritize medical assessment of affected people.",
            "Coordinate appropriate medical assistance."
        ])

    elif "accident" in category_text:
        teams.extend([
            "Road Rescue Team",
            "Medical Response Team"
        ])

        actions.extend([
            "Secure the incident area where safe to do so.",
            "Arrange assessment of injured people.",
            "Coordinate appropriate traffic management."
        ])

    elif "earthquake" in category_text:
        teams.extend([
            "Search & Rescue Team",
            "Structural Assessment Team"
        ])

        actions.extend([
            "Assess structural safety before entering damaged buildings.",
            "Coordinate trained rescue personnel if people are trapped.",
            "Keep people away from potentially unstable structures."
        ])

    elif "rescue" in category_text:
        teams.extend([
            "Search & Rescue Team",
            "Emergency Response Team"
        ])

        actions.extend([
            "Determine the location and needs of people requiring rescue.",
            "Coordinate trained responders for a safe rescue assessment."
        ])

    elif "severe weather" in category_text:
        teams.extend([
            "Severe Weather Response Team",
            "Emergency Response Team"
        ])

        actions.extend([
            "Assess weather-related damage and immediate hazards.",
            "Check whether roads and access routes are safe.",
            "Share appropriate weather safety guidance with affected people.",
            "Coordinate shelter or evacuation assistance when necessary."
        ])

    else:
        teams.append("Emergency Response Team")

        actions.extend([
            "Assess the reported situation and identify immediate hazards.",
            "Determine the appropriate emergency response."
        ])

    # --------------------------------------
    # REQUIREMENT-BASED RESPONSE
    # --------------------------------------

    if "medical" in requirements_text:
        teams.append("Medical Support")

        actions.append(
            "Arrange appropriate medical assistance."
        )

    if "rescue" in requirements_text:
        teams.append("Rescue Support")

        actions.append(
            "Coordinate trained rescue personnel."
        )

    if "shelter" in requirements_text:
        teams.append("Shelter Coordination")

        actions.append(
            "Identify suitable temporary shelter options."
        )

    if "food" in requirements_text:
        teams.append("Relief Supply Team")

        actions.append(
            "Assess food and essential supply requirements."
        )

    if "water" in requirements_text:
        teams.append("Water & Relief Support")

        actions.append(
            "Assess the availability of safe drinking water."
        )

    if "fire response" in requirements_text:
        teams.append("Fire & Rescue Team")

        actions.append(
            "Refer the fire incident to trained fire responders."
        )

    if "weather response" in requirements_text:
        teams.append("Severe Weather Response Team")

        actions.append(
            "Assess weather-related hazards and possible shelter needs."
        )

    if "infrastructure assessment" in requirements_text:
        teams.append("Structural Assessment Team")

        actions.append(
            "Arrange assessment of damaged infrastructure by qualified personnel."
        )

    # --------------------------------------
    # SEVERITY-BASED PRIORITY MESSAGE
    # --------------------------------------

    if severity_text == "critical":
        priority_message = (
            "Urgent assessment and immediate attention "
            "from emergency responders may be required."
        )

    elif severity_text == "high":
        priority_message = (
            "High-priority assessment and appropriate "
            "emergency response are recommended."
        )

    elif severity_text == "medium":
        priority_message = (
            "Assess the situation and arrange appropriate "
            "assistance according to the identified risks."
        )

    else:
        priority_message = (
            "Continue monitoring the report and reassess "
            "if new risks or information become available."
        )

    # --------------------------------------
    # RISK-BASED ACTIONS
    # --------------------------------------

    if "trapped people" in risks_text:
        actions.append(
            "Notify trained rescue personnel if people may be trapped."
        )

    if "infrastructure damage" in risks_text:
        actions.append(
            "Keep people away from potentially unsafe structures until assessed."
        )

    if "severe weather" in risks_text:
        actions.append(
            "Check official weather alerts and local safety guidance."
        )

    if "flooding" in risks_text:
        actions.append(
            "Avoid floodwater and assess safe access routes."
        )

    if "fire" in risks_text:
        actions.append(
            "Keep people away from the fire hazard and contact fire services when needed."
        )

    if "medical emergency" in risks_text:
        actions.append(
            "Arrange prompt medical assessment where required."
        )

    if "transport disruption" in risks_text:
        actions.append(
            "Check route safety before coordinating transport."
        )

    if "power disruption" in risks_text:
        actions.append(
            "Treat damaged electrical infrastructure as hazardous."
        )

    # --------------------------------------
    # REMOVE DUPLICATES, PRESERVE ORDER
    # --------------------------------------

    teams = list(dict.fromkeys(teams))
    actions = list(dict.fromkeys(actions))

    # --------------------------------------
    # RETURN RESULTS
    # --------------------------------------

    return {
        "priority_message": priority_message,
        "teams": teams,
        "actions": actions
    }