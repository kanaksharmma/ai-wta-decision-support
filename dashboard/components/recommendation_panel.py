import streamlit as st

from dashboard.utils.theme import status_color, status_label, CARD_SHADOW


def show_recommendations(recommendations):

    st.subheader("AI Mission Assignments")

    if not recommendations:
        st.info("No recommendations available.")
        return

    for rec in recommendations:

        confidence = rec.get("Confidence (%)", 0)
        color = status_color(confidence)
        status = status_label(confidence)

        st.markdown(
            f'<div style="background:#121C2C; padding:22px; border-radius:18px; '
            f'margin-bottom:18px; border-left:7px solid {color}; box-shadow:{CARD_SHADOW};">'
            f'<h3 style="margin:0;color:white;">{rec["Target"]}</h3>'
            f'<hr>'
            f'<table width="100%">'
            f'<tr><td><b>Target Type</b></td><td>{rec["Type"]}</td>'
            f'<td><b>Weapon</b></td><td>{rec["Weapon"]}</td></tr>'
            f'<tr><td><b>Priority</b></td><td>{rec["Priority"]}</td>'
            f'<td><b>Distance</b></td><td>{rec["Distance (km)"]} km</td></tr>'
            f'<tr><td><b>Confidence</b></td><td style="color:{color};font-size:18px;"><b>{confidence}%</b></td>'
            f'<td><b>Status</b></td><td style="color:{color};"><b>{status}</b></td></tr>'
            f'</table>'
            f'<br><b>AI Reasoning</b>'
            f'<div style="background:#1B263B; padding:12px; border-radius:10px; margin-top:8px;">'
            f'{rec.get("Reason", "")}'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )