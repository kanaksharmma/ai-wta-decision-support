import streamlit as st
import pandas as pd


def show_weapon_usage(recommendations):

    if not recommendations:
        return

    weapons = {}

    for rec in recommendations:
        weapon = rec["Weapon"]
        weapons[weapon] = weapons.get(weapon, 0) + 1

    df = pd.DataFrame({"Weapon": weapons.keys(), "Assignments": weapons.values()})

    st.subheader("Weapon Utilization")
    st.bar_chart(df.set_index("Weapon"))