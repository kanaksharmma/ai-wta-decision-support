import streamlit as st


def initialize():

    defaults = {

        "scenario": "Random",

        "weapons": None,

        "targets": None,

        "logs": [],

        "recommendations": []

    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value