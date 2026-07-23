import streamlit as st
from datetime import datetime

from dashboard.utils.theme import ACCENT


def show_mission_timeline(recommendations):

    st.subheader("Live Mission Timeline")

    if not recommendations:
        st.info("No mission events available.")
        return

    for rec in recommendations:

        now = datetime.now().strftime("%H:%M:%S")

        with st.container(border=True):

            c1, c2 = st.columns([1, 6])

            with c1:
                st.markdown(
                    f'<div style="font-size:14px; font-weight:bold; color:{ACCENT}; '
                    f'text-align:center; padding-top:8px;">{now[:5]}</div>',
                    unsafe_allow_html=True,
                )

            with c2:
                st.markdown(f"""
**Target Detected:** {rec['Target']}

**Weapon Assigned:** {rec['Weapon']}

**AI Confidence:** {rec['Confidence (%)']}%

**Reason**

{rec['Reason']}
""")

            st.divider()