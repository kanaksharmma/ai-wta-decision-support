import requests


API_URL = "http://localhost:8000/assign"


def get_plans_from_api(weapons, target, timeout=3):
    """
    Calls the FastAPI backend for weapon-target assignment plans.
    Returns a list of plan dicts on success, or None if the API
    is unreachable (so the caller can fall back to local logic).
    """

    weapon_payload = [
        {
            "weapon_id": w.weapon_id,
            "name": w.name,
            "range_km": w.range_km,
            "cost": w.cost,
            "kill_probability": w.kill_probability,
            "quantity": w.quantity,
        }
        for w in weapons
    ]

    target_payload = {
        "target_id": target.target_id,
        "target_type": target.target_type,
        "priority": target.priority,
        "distance": target.distance,
        "speed": target.speed,
    }

    try:
        response = requests.post(
            API_URL,
            json={"weapons": weapon_payload, "target": target_payload},
            timeout=timeout,
        )
        response.raise_for_status()
        return response.json()["plans"]

    except requests.exceptions.RequestException:
        return None