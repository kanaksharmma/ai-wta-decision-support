import io
import csv


def generate_targets_csv(targets):
    """
    Builds a CSV (as a string buffer) of full target intelligence data —
    suitable for st.download_button. Returns the CSV content as bytes.
    """

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Target", "Type", "Priority", "Threat Level", "Threat Score",
        "Distance (km)", "ETA (sec)", "Recommended Weapon", "Status"
    ])

    for t in targets:
        writer.writerow([
            t.target_id,
            t.target_type,
            t.priority,
            t.threat_level,
            round(t.threat_score, 3),
            round(t.distance, 2),
            round(t.time_to_impact, 1) if t.time_to_impact != float("inf") else "N/A",
            t.recommended_weapon if t.recommended_weapon else "N/A",
            "Destroyed" if t.destroyed else "Active",
        ])

    return output.getvalue().encode("utf-8")


def generate_recommendations_csv(recommendations):
    """
    Builds a CSV of AI mission assignments (weapon-target recommendations).
    Returns the CSV content as bytes.
    """

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Target", "Type", "Priority", "Distance (km)",
        "Assigned Weapon", "Confidence (%)", "Reason"
    ])

    for rec in recommendations:
        writer.writerow([
            rec.get("Target"),
            rec.get("Type"),
            rec.get("Priority"),
            rec.get("Distance (km)"),
            rec.get("Weapon"),
            rec.get("Confidence (%)"),
            rec.get("Reason", "").replace("\n", " | "),
        ])

    return output.getvalue().encode("utf-8")
