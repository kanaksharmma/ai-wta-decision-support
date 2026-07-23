import streamlit as st

from dashboard.battlefield_plot import create_battlefield_plot
from dashboard.components.mission_gauge import show_mission_gauge
from dashboard.components.threat_distribution import show_threat_distribution


def show_dashboard(weapons, targets, destroyed):

    left, right = st.columns([2.4, 1])

    with left:
        st.subheader("Tactical Battlefield")

        fig = create_battlefield_plot(weapons, targets)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        show_mission_gauge(destroyed, len(targets))
        st.markdown("---")
        show_threat_distribution(targets)