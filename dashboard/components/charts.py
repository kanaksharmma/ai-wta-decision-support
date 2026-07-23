import streamlit as st
import pandas as pd


def show_charts(targets):

    st.subheader("📊 Threat Analytics")

    chart = pd.DataFrame([

        {

            "Target": t.target_id,

            "Threat Score": round(
                t.threat_score,
                3
            ),

            "Confidence": round(
                t.ai_confidence,
                2
            )

        }

        for t in targets

    ])

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Threat Score")

        st.bar_chart(
            chart.set_index("Target")["Threat Score"]
        )

    with col2:

        st.markdown("### AI Confidence")

        st.bar_chart(
            chart.set_index("Target")["Confidence"]
        )