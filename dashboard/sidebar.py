import streamlit as st


def create_sidebar():

    st.sidebar.markdown("""
# MISSION CONTROL
---
""")

    scenario = st.sidebar.selectbox(
        "Mission Scenario",
        ["Random", "Drone Swarm", "Air Strike", "Missile Attack", "Mixed Attack"]
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("## Mission Controls")

    generate = st.sidebar.button("Generate Battlefield", use_container_width=True)
    run_ai = st.sidebar.button("Execute AI Assignment", use_container_width=True)
    reset = st.sidebar.button("Reset Simulation", use_container_width=True)

    st.sidebar.markdown("---")
    st.sidebar.markdown("## Dashboard")

    show_inventory = st.sidebar.toggle("Weapon Inventory", value=True)
    show_targets = st.sidebar.toggle("Target Details", value=True)
    show_chart = st.sidebar.toggle("Analytics", value=True)
    show_timeline = st.sidebar.toggle("Mission Timeline", value=True)

    st.sidebar.markdown("---")
    st.sidebar.markdown("## System Status")

    st.sidebar.success("AI Model Online", icon=None)
    st.sidebar.info("Radar Active", icon=None)
    st.sidebar.warning("Simulation Mode", icon=None)

    st.sidebar.markdown("---")
    st.sidebar.caption("AI Weapon Target Assignment\nDRDO Research Prototype")

    return {
        "scenario": scenario,
        "generate": generate,
        "run_ai": run_ai,
        "reset": reset,
        "show_inventory": show_inventory,
        "show_targets": show_targets,
        "show_chart": show_chart,
        "show_timeline": show_timeline
    }