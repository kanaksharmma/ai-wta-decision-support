import streamlit as st
import plotly.graph_objects as go


def show_mission_gauge(destroyed, total_targets):

    if total_targets == 0:
        percentage = 0
    else:
        percentage = round(
            destroyed / total_targets * 100,
            1
        )

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=percentage,

            number={
                "suffix": "%"
            },

            title={
                "text": "Mission Success"
            },

            gauge={

                "axis": {
                    "range": [0, 100]
                },

                "bar": {
                    "color": "#00BFFF",
                    "thickness": 0.28
                },

                "bgcolor": "#0E1117",

                "borderwidth": 2,

                "bordercolor": "#2E8BFF",

                "steps": [

                    {
                        "range": [0, 40],
                        "color": "#5B1E1E"
                    },

                    {
                        "range": [40, 70],
                        "color": "#7A6514"
                    },

                    {
                        "range": [70, 100],
                        "color": "#114B2A"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "white",
                        "width": 4
                    },

                    "value": percentage

                }

            }

        )

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="#0E1117",

        plot_bgcolor="#0E1117",

        font=dict(
            color="white"
        ),

        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        ),

        height=320

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Destroyed",
            destroyed
        )

    with col2:
        st.metric(
            "Remaining",
            total_targets - destroyed
        )

    if percentage >= 90:

        st.success("Mission Status : Excellent")

    elif percentage >= 70:

        st.info("Mission Status : Good")

    elif percentage >= 50:

        st.warning("Mission Status : Moderate")

    else:

        st.error("Mission Status : Critical")