import streamlit as st

from dashboard.utils.theme import SUCCESS, DANGER, WARNING, TEXT_MUTED, CARD_BG, CARD_BORDER, CARD_SHADOW


def show_weapon_table(weapons):

    st.subheader("Weapon Inventory")

    cols = st.columns(3)

    for index, weapon in enumerate(weapons):

        with cols[index % 3]:

            if weapon.quantity <= 1:
                status = "CRITICAL"
                color = DANGER
            elif weapon.quantity <= 3:
                status = "LOW"
                color = WARNING
            else:
                status = "READY"
                color = SUCCESS

            pk = round(weapon.kill_probability * 100)

            st.markdown(
                f'<div style="background:{CARD_BG}; border:1px solid {CARD_BORDER}; '
                f'border-radius:18px; padding:20px; margin-bottom:18px; box-shadow:{CARD_SHADOW};">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;">'
                f'<h3 style="margin:0;color:white;">{weapon.name}</h3>'
                f'<span style="color:{color};font-weight:bold;font-size:15px;">{status}</span>'
                f'</div>'
                f'<hr style="border-color:rgba(255,255,255,.08);">'
                f'<div style="display:flex;justify-content:space-between;margin-top:10px;">'
                f'<span style="color:{TEXT_MUTED};">Range</span><b style="color:white;">{weapon.range_km} km</b></div>'
                f'<div style="display:flex;justify-content:space-between;margin-top:10px;">'
                f'<span style="color:{TEXT_MUTED};">Kill Probability</span><b style="color:#2FB6FF;">{pk}%</b></div>'
                f'<div style="display:flex;justify-content:space-between;margin-top:10px;">'
                f'<span style="color:{TEXT_MUTED};">Ammo</span><b style="color:{color};">{weapon.quantity}</b></div>'
                f'<div style="display:flex;justify-content:space-between;margin-top:10px;">'
                f'<span style="color:{TEXT_MUTED};">Cost</span><b style="color:white;">${weapon.cost}</b></div>'
                f'<div style="margin-top:18px;"><div style="height:10px;background:#2A3245;border-radius:20px;overflow:hidden;">'
                f'<div style="width:{min(100, weapon.quantity*12)}%;height:100%;background:{color};"></div>'
                f'</div></div>'
                f'</div>',
                unsafe_allow_html=True,
            )