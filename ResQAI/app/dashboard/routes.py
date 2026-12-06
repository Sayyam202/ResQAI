from flask import Blueprint, render_template, session

from app.models import EmergencyReport


dashboard = Blueprint("dashboard", __name__)


# ==========================================
# DSA: MAX HEAP / PRIORITY QUEUE
# ==========================================

SEVERITY_PRIORITY = {
    "Critical": 4,
    "High": 3,
    "Medium": 2,
    "Low": 1
}


def report_priority(report):
    """Higher severity and score mean higher priority."""

    severity_rank = SEVERITY_PRIORITY.get(
        report.severity, 0
    )

    score = float(report.priority_score or 0)

    return severity_rank, score


def report_heap_key(report):
    """Use report date and ID to break priority ties."""

    created_at = report.created_at

    if created_at is not None:
        created_at = created_at.timestamp()
    else:
        created_at = 0

    return (
        report_priority(report),
        created_at,
        report.id or 0
    )


def sift_down(heap, size, root):
    """Restore the Max Heap property."""

    while True:
        largest = root

        left = 2 * root + 1
        right = 2 * root + 2

        if (
            left < size
            and report_heap_key(heap[left])
            > report_heap_key(heap[largest])
        ):
            largest = left

        if (
            right < size
            and report_heap_key(heap[right])
            > report_heap_key(heap[largest])
        ):
            largest = right

        if largest == root:
            break

        heap[root], heap[largest] = (
            heap[largest],
            heap[root]
        )

        root = largest


def heapify_reports(reports):
    """
    Build a Max Heap and extract reports in priority order.

    Higher severity, higher priority score, and newer
    reports come first.
    """

    heap = list(reports)
    size = len(heap)

    # Build Max Heap: O(n)
    for index in range(size // 2 - 1, -1, -1):
        sift_down(heap, size, index)

    # Extract reports in descending priority order.
    sorted_reports = []

    while heap:
        sorted_reports.append(heap[0])

        last_item = heap.pop()

        if heap:
            heap[0] = last_item
            sift_down(heap, len(heap), 0)

    return sorted_reports


# ==========================================
# GET ALL EMERGENCY REPORTS
# ==========================================

def get_user_reports():
    """
    Login is not required.
    Return all emergency reports, including old reports.
    """

    reports = EmergencyReport.query.all()

    return heapify_reports(reports)


# ==========================================
# MAIN DASHBOARD
# ==========================================

@dashboard.route("/dashboard")
def index():

    if not session.get("reporter"):
        from flask import redirect, url_for
        return redirect(url_for("profile.setup_profile"))

    reports = get_user_reports()

    # --------------------------------------
    # TOTAL AND SEVERITY STATISTICS
    # --------------------------------------

    total_reports = len(reports)

    critical_reports = sum(
        1 for report in reports
        if report.severity == "Critical"
    )

    high_reports = sum(
        1 for report in reports
        if report.severity == "High"
    )

    medium_reports = sum(
        1 for report in reports
        if report.severity == "Medium"
    )

    low_reports = sum(
        1 for report in reports
        if report.severity == "Low"
    )

    # --------------------------------------
    # STATUS STATISTICS
    # --------------------------------------

    pending_reports = sum(
        1 for report in reports
        if (report.status or "Pending") == "Pending"
    )

    in_progress_reports = sum(
        1 for report in reports
        if report.status == "In Progress"
    )

    resolved_reports = sum(
        1 for report in reports
        if report.status == "Resolved"
    )

    # --------------------------------------
    # CATEGORY STATISTICS
    # --------------------------------------

    category_counts = {}

    for report in reports:

        category = report.category or "Other"

        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    severity_counts = {
        "Critical": critical_reports,
        "High": high_reports,
        "Medium": medium_reports,
        "Low": low_reports
    }

    status_counts = {
        "Pending": pending_reports,
        "In Progress": in_progress_reports,
        "Resolved": resolved_reports
    }

    # --------------------------------------
    # RESPONSE TEAM STATISTICS
    # --------------------------------------

    response_team_counts = {}

    for report in reports:

        if not report.response_teams:
            continue

        teams = report.response_teams.split(",")

        for team in teams:

            team = team.strip()

            if team:
                response_team_counts[team] = (
                    response_team_counts.get(team, 0) + 1
                )

    # --------------------------------------
    # AI INSIGHTS
    # --------------------------------------

    ai_insights = []

    if critical_reports:
        ai_insights.append(
            f"{critical_reports} critical emergency report(s) "
            "require immediate attention."
        )

    if high_reports:
        ai_insights.append(
            f"{high_reports} high-priority incident(s) identified."
        )

    if pending_reports:
        ai_insights.append(
            f"{pending_reports} incident(s) are awaiting response."
        )

    if in_progress_reports:
        ai_insights.append(
            f"{in_progress_reports} incident(s) are in progress."
        )

    if resolved_reports:
        ai_insights.append(
            f"{resolved_reports} incident(s) have been resolved."
        )

    if total_reports == 0:
        ai_insights.append(
            "No emergency reports available yet."
        )

    # --------------------------------------
    # MOST COMMON CATEGORY
    # --------------------------------------

    most_common_category = (
        max(category_counts, key=category_counts.get)
        if category_counts
        else "None"
    )

    # --------------------------------------
    # MOST REQUIRED RESPONSE TEAM
    # --------------------------------------

    most_required_team = (
        max(
            response_team_counts,
            key=response_team_counts.get
        )
        if response_team_counts
        else "None"
    )

    # --------------------------------------
    # DASHBOARD TEMPLATE
    # --------------------------------------

    return render_template(
        "dashboard.html",
        reports=reports,
        reporter=session.get("reporter", {}),
        total_reports=total_reports,
        critical_reports=critical_reports,
        high_reports=high_reports,
        medium_reports=medium_reports,
        low_reports=low_reports,
        pending_reports=pending_reports,
        in_progress_reports=in_progress_reports,
        resolved_reports=resolved_reports,
        category_counts=category_counts,
        severity_counts=severity_counts,
        status_counts=status_counts,
        response_team_counts=response_team_counts,
        ai_insights=ai_insights,
        most_common_category=most_common_category,
        most_required_team=most_required_team
    )


# ==========================================
# DSA MAX HEAP VISUALIZER
# ==========================================

@dashboard.route("/heap-visualizer")
def heap_visualizer():

    if not session.get("reporter"):
        from flask import redirect, url_for
        return redirect(url_for("profile.setup_profile"))

    reports = get_user_reports()

    heap_items = []

    for report in reports:

        heap_items.append({
            "id": report.id,
            "title": report.title or "Untitled emergency",
            "severity": report.severity or "Unknown",
            "priority": float(report.priority_score or 0),
            "location": report.location or "Unknown",
            "status": report.status or "Pending",
            "created_at": (
                report.created_at.timestamp()
                if report.created_at
                else 0
            )
        })

    return render_template(
        "heap_visualizer.html",
        heap_items=heap_items
    )