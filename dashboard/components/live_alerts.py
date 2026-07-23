import streamlit as st


def show_live_alerts(targets):

    critical = 0
    high = 0

    for t in targets:

        if t.destroyed:
            continue

        threat = getattr(t, "threat_level", "Medium")

        if threat == "Critical":
            critical += 1
        elif threat == "High":
            high += 1

    if critical:
        st.error(f"{critical} Critical Threat(s) detected. Immediate interception required.", icon=None)
    elif high:
        st.warning(f"{high} High Threat(s) detected.", icon=None)
    else:
        st.success("Airspace Secure", icon=None)