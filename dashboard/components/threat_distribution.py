import streamlit as st
import pandas as pd


def show_threat_distribution(targets):

    levels = {}

    for t in targets:
        level = getattr(t, "threat_level", "Medium")
        levels[level] = levels.get(level, 0) + 1

    df = pd.DataFrame({"Threat": levels.keys(), "Count": levels.values()})

    st.subheader("Threat Distribution")
    st.bar_chart(df.set_index("Threat"))