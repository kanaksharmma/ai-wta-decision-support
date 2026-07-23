import streamlit as st


def show_mission_analytics(targets, weapons, recommendations):

    st.subheader("Mission Analytics")

    total_targets = len(targets)
    destroyed = sum(t.destroyed for t in targets)
    active = total_targets - destroyed

    mission_success = (destroyed / total_targets * 100) if total_targets else 0

    avg_confidence = (
        sum(r["Confidence (%)"] for r in recommendations) / len(recommendations)
        if recommendations else 0
    )

    inventory_used = (
        sum(1 for w in weapons if w.quantity == 0) / len(weapons) * 100
        if weapons else 0
    )

    if avg_confidence >= 90:
        risk = "LOW"
    elif avg_confidence >= 75:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### Mission Success")
        st.progress(mission_success / 100)
        st.metric("Mission Success", f"{mission_success:.1f}%")

        st.markdown("### Threat Neutralized")
        st.progress(destroyed / total_targets if total_targets else 0)
        st.metric("Destroyed", f"{destroyed}/{total_targets}")

    with c2:
        st.markdown("### AI Confidence")
        st.progress(avg_confidence / 100)
        st.metric("Average Confidence", f"{avg_confidence:.1f}%")

        st.markdown("### Weapon Usage")
        st.progress(inventory_used / 100)
        st.metric("Inventory Used", f"{inventory_used:.1f}%")

    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("Mission Risk", risk)
    col2.metric("Active Threats", active)
    col3.metric("Assignments", len(recommendations))