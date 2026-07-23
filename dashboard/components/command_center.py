import streamlit as st


def show_command_center(recommendations):

    st.subheader("🧠 AI Command Center")

    if not recommendations:

        st.info("No AI recommendation available.")

        return

    rec = recommendations[0]

    confidence = rec.get("Confidence (%)", 0)

    if confidence >= 90:
        status = "🟢 HIGH CONFIDENCE"

    elif confidence >= 75:
        status = "🟡 MODERATE"

    else:
        status = "🔴 LOW"

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Selected Weapon",
            rec["Weapon"]
        )

        st.metric(
            "Target",
            rec["Target"]
        )

        st.metric(
            "Priority",
            rec["Priority"]
        )

    with col2:

        st.metric(
            "Confidence",
            f"{confidence}%"
        )

        st.metric(
            "Status",
            status
        )

        st.metric(
            "Distance",
            f"{rec['Distance (km)']} km"
        )

    st.success(rec["Reason"])