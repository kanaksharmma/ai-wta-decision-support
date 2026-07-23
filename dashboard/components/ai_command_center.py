import streamlit as st


def show_ai_command_center(recommendations):

    st.subheader("AI Command Center")

    if not recommendations:

        st.warning("Run AI Assignment to generate recommendations.")

        return

    best = max(
        recommendations,
        key=lambda x: x["Confidence (%)"]
    )

    left, right = st.columns([2, 1])

    with left:

        st.markdown(
            f'<div style="background:linear-gradient(145deg,#101826,#1B263B); '
            f'border-radius:18px; padding:25px; border:1px solid rgba(0,255,255,.15);">'
            f'<h2 style="margin-top:0;color:#00D4FF;">Current AI Decision</h2>'
            f'<hr>'
            f'<h3>{best["Target"]}</h3>'
            f'<b>Weapon Selected</b><br>{best["Weapon"]}<br><br>'
            f'<b>Priority</b><br>{best["Priority"]}<br><br>'
            f'<b>Distance</b><br>{best["Distance (km)"]} km'
            f'</div>',
            unsafe_allow_html=True
        )

    with right:

        confidence = best["Confidence (%)"]

        color = "#00FF88"

        if confidence < 75:
            color = "#FFA500"

        if confidence < 50:
            color = "#FF4444"

        st.markdown(
            f'<div style="background:#141E30; border-radius:18px; padding:25px; text-align:center;">'
            f'<h2 style="color:{color};">{confidence}%</h2>'
            f'<b>AI Confidence</b>'
            f'<hr>'
            f'Mission Status<br>READY'
            f'</div>',
            unsafe_allow_html=True
        )

    st.markdown("### AI Reasoning")

    st.success(best["Reason"])
