"""
Central color/style constants for the dashboard.
Change a value here and it updates everywhere it's used —
no more hunting through 12 files for one shade of red.
"""

ACCENT = "#2FB6FF"        # primary accent (cyan-blue)
SUCCESS = "#20C997"       # ready / destroyed / good
WARNING = "#F5A623"       # medium / low ammo
DANGER = "#FF4D5E"        # critical / low confidence

TEXT_PRIMARY = "#F4F8FF"
TEXT_MUTED = "#8FA2B8"

CARD_BG = "linear-gradient(145deg,#121826,#1A2336)"
CARD_BORDER = "rgba(47,182,255,.18)"
CARD_SHADOW = "0 10px 25px rgba(0,0,0,.35)"

PANEL_BG = "#121C2C"


def status_color(confidence: float) -> str:
    """Returns the standard status color for a confidence percentage."""
    if confidence >= 90:
        return SUCCESS
    if confidence >= 75:
        return WARNING
    return DANGER


def status_label(confidence: float) -> str:
    if confidence >= 90:
        return "MISSION READY"
    if confidence >= 75:
        return "MODERATE"
    return "LOW CONFIDENCE"