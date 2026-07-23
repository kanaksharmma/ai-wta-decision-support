import streamlit as st


def show_ai_decision(recommendations):

    st.subheader("AI Decision Center")

    if not recommendations:
        st.info("Generate recommendations.")
        return

    rec = recommendations[0]
    confidence = rec.get("Confidence (%)", 0)

    st.metric("Confidence", f"{confidence}%")
    st.markdown("---")

    st.write(f"### {rec['Target']}")
    st.write(f"Weapon : **{rec['Weapon']}**")
    st.write(f"Priority : **{rec['Priority']}**")

    st.success(rec["Reason"], icon=None)