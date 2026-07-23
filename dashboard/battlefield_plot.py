import plotly.graph_objects as go


def create_battlefield_plot(weapons, targets):

    fig = go.Figure()

    fig.update_layout(
        paper_bgcolor="#0B1220",
        plot_bgcolor="#0B1220",
    )

    # ======================================================
    # BASE
    # ======================================================

    fig.add_trace(
        go.Scatter(
            x=[0],
            y=[0],
            mode="markers+text",
            marker=dict(
                size=24,
                symbol="square",
                color="#00BFFF",
                line=dict(color="white", width=2)
            ),
            text=["BASE"],
            textposition="top center",
            name="Base",
            hovertemplate="<b>Defence Base</b><extra></extra>"
        )
    )

    # ======================================================
    # BASE RADAR GLOW
    # ======================================================

    fig.add_shape(
        type="circle",
        x0=-15,
        y0=-15,
        x1=15,
        y1=15,
        line=dict(
            color="rgba(0,255,255,0.6)",
            width=2
        )
    )

    # ======================================================
    # RADAR RINGS
    # ======================================================

    for radius in [50, 100, 150, 200]:

        fig.add_shape(
            type="circle",
            x0=-radius,
            y0=-radius,
            x1=radius,
            y1=radius,
            line=dict(
                color="rgba(255,255,255,0.15)",
                dash="dot"
            )
        )

    fig.add_shape(
        type="circle",
        x0=-220,
        y0=-220,
        x1=220,
        y1=220,
        fillcolor="rgba(0,255,255,0.02)",
        line=dict(
            color="rgba(0,0,0,0)"
        ),
        layer="below"
    )

    # ======================================================
    # WEAPON RANGE
    # ======================================================

    colors = [
        "rgba(0,174,239,0.10)",
        "rgba(0,255,150,0.10)",
        "rgba(255,170,0,0.10)",
        "rgba(255,60,60,0.10)",
        "rgba(255,255,0,0.08)"
    ]

    for i, weapon in enumerate(weapons):

        fig.add_shape(
            type="circle",
            x0=-weapon.range_km,
            y0=-weapon.range_km,
            x1=weapon.range_km,
            y1=weapon.range_km,
            line=dict(
                color=colors[i % len(colors)],
                width=1
            )
        )

    # ======================================================
    # TARGET STYLES
    # ======================================================

    symbol_map = {
        "Drone": "x",
        "UAV": "diamond",
        "Aircraft": "triangle-up",
        "Helicopter": "triangle-down",
        "Cruise Missile": "star",
        "Ballistic Missile": "hexagram"
    }

    color_map = {
        "Critical": "#FF2D2D",
        "High": "#FF9900",
        "Medium": "#FFD000",
        "Low": "#00FF88"
    }

    active_x = []
    active_y = []
    active_text = []
    active_symbols = []
    active_colors = []

    destroyed_x = []
    destroyed_y = []
    destroyed_text = []

    # ======================================================
    # TARGETS
    # ======================================================

    for target in targets:

        threat = getattr(target, "threat_level", "Medium")

        if target.destroyed:

            destroyed_x.append(target.x)
            destroyed_y.append(target.y)

            destroyed_text.append(
                f"""
<b>{target.target_id}</b><br>
Status : Destroyed
"""
            )

        else:

            active_x.append(target.x)
            active_y.append(target.y)

            active_symbols.append(
                symbol_map.get(
                    target.target_type,
                    "circle"
                )
            )

            active_colors.append(
                color_map.get(
                    threat,
                    "#00FFFF"
                )
            )

            active_text.append(
                f"""
<b>{target.target_id}</b><br>
Type : {target.target_type}<br>
Threat : {threat}<br>
Priority : {target.priority}<br>
Distance : {round(target.distance,1)} km
"""
            )

    # ======================================================
    # ACTIVE TARGETS
    # ======================================================

    fig.add_trace(
        go.Scatter(
            x=active_x,
            y=active_y,
            mode="markers",
            marker=dict(
                size=26,
                color=active_colors,
                symbol=active_symbols,
                line=dict(
                    color="white",
                    width=2
                )
            ),
            text=active_text,
            hoverlabel=dict(
                bgcolor="#111827",
                bordercolor="#00E5FF",
                font_size=13
            ),
            hovertemplate="%{text}<extra></extra>",
            name="Active Targets"
        )
    )

    # ======================================================
    # DESTROYED TARGETS
    # ======================================================

    fig.add_trace(
        go.Scatter(
            x=destroyed_x,
            y=destroyed_y,
            mode="markers",
            marker=dict(
                size=20,
                color="rgba(0,255,136,0.85)",
                symbol="x",
                line=dict(
                    width=2,
                    color="white"
                )
            ),
            text=destroyed_text,
            hovertemplate="%{text}<extra></extra>",
            name="Destroyed"
        )
    )

    # ======================================================
    # WEAPON LABELS
    # ======================================================

    for weapon in weapons:

        fig.add_trace(
            go.Scatter(
                x=[0],
                y=[0],
                mode="text",
                text=[weapon.name],
                textposition="bottom center",
                textfont=dict(
                    size=11,
                    color="#A7D8FF"
                ),
                showlegend=False,
                hoverinfo="skip"
            )
        )
        
    # ======================================================
    # AI ASSIGNMENT LINES
    # ======================================================

    for target in targets:

        if target.destroyed:

            # Glow
            fig.add_trace(
                go.Scatter(
                    x=[0, target.x],
                    y=[0, target.y],
                    mode="lines",
                    line=dict(
                        color="rgba(0,229,255,0.18)",
                        width=10
                    ),
                    hoverinfo="skip",
                    showlegend=False
                )
            )

            # Laser
            fig.add_trace(
                go.Scatter(
                    x=[0, target.x],
                    y=[0, target.y],
                    mode="lines",
                    line=dict(
                        color="#00E5FF",
                        width=3,
                        dash="dash"
                    ),
                    hoverinfo="skip",
                    showlegend=False
                )
            )

    # ======================================================
    # LAYOUT
    # ======================================================

    fig.update_layout(

        title=dict(
            text="Live Battlefield Tactical View",
            x=0.5,
            font=dict(
                size=24,
                color="white"
            )
        ),

        template="plotly_dark",
        paper_bgcolor="#0B0F19",
        plot_bgcolor="#0B0F19",
        height=720,
        hovermode="closest",

        margin=dict(
            l=20,
            r=20,
            t=70,
            b=20
        ),

        font=dict(
            size=14,
            color="white"
        ),

        xaxis=dict(
            title="East / West (km)",
            showgrid=True,
            gridcolor="rgba(0,255,255,0.08)",
            zeroline=True,
            zerolinecolor="rgba(0,255,255,0.35)",
            dtick=25
        ),

        yaxis=dict(
            title="North / South (km)",
            showgrid=True,
            gridcolor="rgba(0,255,255,0.08)",
            zeroline=True,
            zerolinecolor="rgba(0,255,255,0.35)",
            scaleanchor="x",
            dtick=25
        ),

        legend=dict(
            orientation="h",
            y=1.02,
            x=0
        )

    )

    return fig    