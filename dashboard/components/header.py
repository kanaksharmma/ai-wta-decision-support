import streamlit as st


def show_header():

    st.markdown("""

# AI DEFENCE COMMAND CENTER

### AI-Powered Weapon Target Assignment System

""")

    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:
        st.success("Mission Status : ACTIVE", icon=None)

    with col2:
        st.info("AI Model : GAT", icon=None)

    with col3:
        st.warning("Mode : Simulation", icon=None)

    st.divider()