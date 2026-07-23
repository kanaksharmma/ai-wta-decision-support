import streamlit as st

from dashboard.utils.theme import SUCCESS, DANGER, WARNING, TEXT_MUTED, CARD_BG, CARD_BORDER, CARD_SHADOW


def show_target_table(targets):

    st.subheader("Target Intelligence")

    cols = st.columns(3)

    for index, target in enumerate(targets):

        with cols[index % 3]:

            if target.destroyed:
                status = "DESTROYED"
                color = SUCCESS
            else:
                status = "ACTIVE"
                color = DANGER

            threat = getattr(target, "threat_level", "Medium")

            if threat == "Critical":
                threat_color = DANGER
            elif threat == "High":
                threat_color = WARNING
            elif threat == "Medium":
                threat_color = "#FFD54F"
            else:
                threat_color = SUCCESS

            st.markdown(
                f'<div style="background:{CARD_BG}; border:1px solid {CARD_BORDER}; '
                f'border-radius:18px; padding:20px; margin-bottom:18px; box-shadow:{CARD_SHADOW};">'
                f'<h3 style="margin:0;color:white;">{target.target_id}</h3>'
                f'<hr style="border-color:rgba(255,255,255,.08);">'
                f'<b style="color:{TEXT_MUTED};">Type</b><br><span style="color:white;">{target.target_type}</span><br><br>'
                f'<b style="color:{TEXT_MUTED};">Threat</b><br>'
                f'<span style="color:{threat_color};font-weight:bold;">{threat}</span><br><br>'
                f'<b style="color:{TEXT_MUTED};">Priority</b><br><span style="color:white;">{target.priority}</span><br><br>'
                f'<b style="color:{TEXT_MUTED};">Distance</b><br><span style="color:white;">{round(target.distance,1)} km</span><br><br>'
                f'<b style="color:{TEXT_MUTED};">Status</b><br>'
                f'<span style="color:{color};font-weight:bold;font-size:16px;">{status}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )