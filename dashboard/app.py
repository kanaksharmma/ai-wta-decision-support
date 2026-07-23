import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from dashboard.components.live_alerts import show_live_alerts
from dashboard.components.ai_command_center import show_ai_command_center
from dashboard.components.target_table import show_target_table
from dashboard.components.recommendation_table import show_target_dataframe
from dashboard.components.weapon_table import show_weapon_table
from dashboard.components.confidence_chart import show_confidence_chart
from services.report_generator import generate_report
from services.csv_exporter import generate_targets_csv, generate_recommendations_csv
from dashboard.components.weapon_usage import show_weapon_usage
from dashboard.components.ai_decision_panel import show_ai_decision
from dashboard.components.dashboard_layout import show_dashboard
from dashboard.components.mission_timeline import show_mission_timeline
from dashboard.components.mission_analytics import show_mission_analytics
from dashboard.components.recommendation_panel import show_recommendations
from dashboard.components.metric_cards import show_metric_cards
from dashboard.components.session_manager import initialize as initialize_session
from dashboard.services.api_client import get_plans_from_api
from dashboard.utils.constants import PAGE_TITLE, PAGE_ICON, LAYOUT
from simulator.battle_engine import BattleEngine
from simulator.threat_assessment import ThreatAssessment
from simulator.threat_classifier import ThreatClassifier
from simulator.scenario import create_scenario
from simulator.scenario_generator import (
    drone_swarm,
    missile_attack,
    air_strike,
    mixed_attack
)

from optimizer.wta_optimizer import WTAOptimizer

from dashboard.components.battle_log import show_battle_log
from dashboard.sidebar import create_sidebar
from dashboard.battlefield_plot import create_battlefield_plot

import streamlit as st
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT
)


def load_css():
    css_path = Path(__file__).resolve().parent / "assets" / "style.css"
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css()
import pandas as pd


# -------------------------------------------------
# PAGE SETTINGS
# -------------------------------------------------

from dashboard.components.header import show_header

show_header()

st.markdown(
"""
<div style="background:#141E30; padding:12px; border-radius:12px; margin-bottom:20px; text-align:center; font-size:18px;">
AI ONLINE&nbsp;&nbsp;&nbsp;&nbsp;
DEFENCE GRID ACTIVE&nbsp;&nbsp;&nbsp;&nbsp;
SATELLITE CONNECTED&nbsp;&nbsp;&nbsp;&nbsp;
COMMAND READY
</div>
""",
unsafe_allow_html=True
)

st.markdown(
"""
<div style="background:linear-gradient(90deg,#111827,#18243A); padding:14px 20px; border-left:5px solid #00E5FF; border-radius:12px; margin-top:10px; margin-bottom:15px; box-shadow:0 6px 18px rgba(0,0,0,.35);">
<div style="margin:0;color:white;font-weight:700;font-size:1.4rem;">Real-Time Battlefield Monitoring</div>
<p style="margin-top:6px;margin-bottom:0;color:#9FB3C8;font-size:15px;">Live tactical battlefield visualization with AI-assisted weapon assignment</p>
</div>
""",
unsafe_allow_html=True
)

controls = create_sidebar()

# -------------------------------------------------
# SESSION STATE
# -------------------------------------------------

initialize_session()

# -------------------------------------------------
# GENERATE SCENARIO
# -------------------------------------------------

if controls["generate"] or st.session_state.weapons is None:

    st.session_state.scenario = controls["scenario"]

    if controls["scenario"] == "Drone Swarm":
        weapons, targets = drone_swarm()
    elif controls["scenario"] == "Missile Attack":
        weapons, targets = missile_attack()
    elif controls["scenario"] == "Air Strike":
        weapons, targets = air_strike()
    elif controls["scenario"] == "Mixed Attack":
        weapons, targets = mixed_attack()
    else:
        weapons, targets = create_scenario()

    st.session_state.weapons = weapons
    st.session_state.targets = targets

# -------------------------------------------------
# RESET
# -------------------------------------------------

if controls["reset"]:
    st.session_state.weapons = None
    st.session_state.targets = None
    st.rerun()

# -------------------------------------------------
# LOAD CURRENT SCENARIO
# -------------------------------------------------

weapons = st.session_state.weapons
targets = st.session_state.targets

engine = BattleEngine(weapons, targets)
optimizer = WTAOptimizer()

threat_assessor = ThreatAssessment()
threat_classifier = ThreatClassifier()

for target in targets:
    target.threat_score = threat_assessor.calculate(target)
    target.threat_level = threat_classifier.classify(target.threat_score)

recommendations = []
multi_plans = {}  # target_id -> top 3 candidate plans

destroyed = sum(t.destroyed for t in targets)
active = len(targets) - destroyed

# -------------------------------------------------
# RUN AI
# -------------------------------------------------

if controls["run_ai"]:

    result = engine.run()

    destroyed = result["destroyed"]
    active = result["active"]
    recommendations = result["recommendations"]
    logs = result["logs"]

else:

    logs = []
    recommendations = []
    destroyed = 0

    with st.spinner("Running AI assignment — computing SHAP explanations..."):

        for target in targets:

            if target.destroyed:
                continue

            weapon = None
            reason = None
            api_plans = get_plans_from_api(weapons, target)

            if api_plans:

                matched_plans = []

                for p in api_plans:
                    matched_weapon = next(
                        (w for w in weapons if w.name == p["weapon"]),
                        None
                    )
                    if matched_weapon is not None:
                        matched_plans.append({
                            "weapon": matched_weapon,
                            "score": p["score"],
                            "ai_score": p["ai_score"],
                            "reason": p["reason"],
                        })

                if matched_plans:
                    multi_plans[target.target_id] = matched_plans
                    weapon = matched_plans[0]["weapon"]
                    reason = matched_plans[0]["reason"]

            if weapon is None:
                plans = optimizer.generate_plans(weapons, target, top_n=3)
                if plans:
                    multi_plans[target.target_id] = plans
                    weapon = plans[0]["weapon"]
                    reason = plans[0]["reason"]

            if weapon is not None:

                confidence = round(weapon.kill_probability * 100, 2)

                target.recommended_weapon = weapon.name
                target.ai_confidence = confidence
                target.assignment_reason = "\n".join(reason)

                recommendations.append({
                    "Target": target.target_id,
                    "Type": target.target_type,
                    "Priority": target.priority,
                    "Distance (km)": round(target.distance, 2),
                    "Weapon": weapon.name,
                    "Confidence (%)": confidence,
                    "Reason": "\n".join(reason)
                })

                weapon.fire()
                target.destroyed = True
                destroyed += 1

        active = len(targets) - sum(t.destroyed for t in targets)

# -------------------------------------------------
# HEADER
# -------------------------------------------------

st.success(f"Current Scenario : {st.session_state.scenario}")

show_metric_cards(weapons, targets, destroyed, active)

show_live_alerts(targets)

# -------------------------------------------------
# BATTLEFIELD
# -------------------------------------------------

st.divider()

show_dashboard(weapons, targets, destroyed)

# -------------------------------------------------
# WEAPON INVENTORY
# -------------------------------------------------

if controls["show_inventory"]:
    st.divider()
    show_weapon_table(weapons)

# -------------------------------------------------
# AI RECOMMENDATIONS
# -------------------------------------------------

if recommendations:

    st.divider()

    show_ai_command_center(recommendations)
    show_recommendations(recommendations)
    show_mission_timeline(recommendations)
    show_ai_decision(recommendations)
    show_mission_analytics(targets, weapons, recommendations)
    show_weapon_usage(recommendations)
    show_confidence_chart(recommendations)

    # -------------------------------------------------
    # MULTI-PLAN STRATEGY VIEW
    # -------------------------------------------------
    if multi_plans:
        st.divider()
        st.subheader("Alternative Assignment Plans")

        for target_id, plans in multi_plans.items():
            with st.expander(f"Target {target_id} — top {len(plans)} options"):
                for rank, plan in enumerate(plans, start=1):
                    st.markdown(
                        f"**#{rank} — {plan['weapon'].name}** "
                        f"(score: {plan['score']}, AI confidence: {plan['ai_score']})"
                    )
                    st.caption(", ".join(plan["reason"]))

# -------------------------------------------------
# TARGET PRIORITY
# -------------------------------------------------

if controls["show_chart"]:

    st.divider()
    st.subheader("Target Priority")

    priority_df = pd.DataFrame([
        {"Target": t.target_id, "Priority": t.priority}
        for t in targets
    ])

    st.bar_chart(priority_df.set_index("Target"))

# -------------------------------------------------
# TARGET TABLE
# -------------------------------------------------

if controls["show_targets"]:

    st.divider()
    show_target_table(targets)

    st.divider()
    show_target_dataframe(targets)

    st.divider()
    show_battle_log(logs)

# -------------------------------------------------
# MISSION REPORTS & EXPORT
# -------------------------------------------------

st.divider()
st.subheader("Mission Reports & Export")

col1, col2, col3 = st.columns(3)

with col1:
    st.download_button(
        label="Download Targets (CSV)",
        data=generate_targets_csv(targets),
        file_name="wta_targets.csv",
        mime="text/csv",
        use_container_width=True,
    )

with col2:
    if recommendations:
        st.download_button(
            label="Download Assignments (CSV)",
            data=generate_recommendations_csv(recommendations),
            file_name="wta_assignments.csv",
            mime="text/csv",
            use_container_width=True,
        )
    else:
        st.button("Download Assignments (CSV)", disabled=True, use_container_width=True)

with col3:
    if st.button("Generate PDF Mission Report", use_container_width=True):
        report_path = generate_report(recommendations, targets, weapons)
        with open(report_path, "rb") as f:
            st.download_button(
                label="Download Mission Report (PDF)",
                data=f.read(),
                file_name="mission_report.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
