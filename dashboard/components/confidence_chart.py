import streamlit as st
import pandas as pd


def show_confidence_chart(recommendations):

    if not recommendations:
        return

    df = pd.DataFrame(recommendations)

    st.subheader("AI Confidence")

    st.bar_chart(
        df.set_index("Target")[
            "Confidence (%)"
        ]
    )