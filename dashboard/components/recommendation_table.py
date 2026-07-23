import streamlit as st
import pandas as pd


def show_target_dataframe(targets):

    rows = []

    for t in targets:

        rows.append({

            "Target": t.target_id,

            "Type": t.target_type,

            "Priority": t.priority,

            "Threat": t.threat_level,

            "Threat Score": round(
                t.threat_score,
                3
            ),

            "Distance": round(
                t.distance,
                2
            ),

            "ETA": (
                round(t.time_to_impact, 1)
                if t.time_to_impact != float("inf")
                else "N/A"
            ),

            "Weapon": t.recommended_weapon,

            "Status": (
                "Destroyed"
                if t.destroyed
                else "Active"
            )

        })

    st.subheader("Detailed Target Data")

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True
    )