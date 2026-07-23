import streamlit as st


def show_metric_cards(weapons, targets, destroyed, active):

    total_weapons = len(weapons)
    total_targets = len(targets)

    cards = st.columns(4)

    data = [
        ("Weapons Ready", total_weapons, "#00D4FF"),
        ("Targets", total_targets, "#FFD93D"),
        ("Neutralized", destroyed, "#00FF88"),
        ("Active Threats", active, "#FF4D4D"),
    ]

    for col, (title, value, color) in zip(cards, data):

        with col:
            st.markdown(
                f'<div style="background:linear-gradient(145deg,#141E30,#1F2B40); '
                f'border:1px solid rgba(255,255,255,.08); border-radius:22px; '
                f'padding:20px; min-height:130px; box-shadow:0 8px 30px rgba(0,0,0,.35); '
                f'display:flex; flex-direction:column; justify-content:space-between;">'
                f'<div style="font-size:15px; color:#BFD3E6;">{title}</div>'
                f'<div style="margin-top:12px; font-size:40px; font-weight:bold; '
                f'color:{color}; line-height:1;">{value}</div>'
                f'</div>',
                unsafe_allow_html=True
            )
