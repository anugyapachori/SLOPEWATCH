
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import math

# ============================================================
# SLOPEWATCH
# Landslide Monitoring and Geotechnical Screening Prototype
# ============================================================

st.set_page_config(
    page_title="SLOPEWATCH",
    page_icon="⛰️",
    layout="wide"
)

# ---------------------- CONFIGURATION -----------------------

st.markdown("""
<style>
    .main-title {
        font-size: 2.4rem;
        font-weight: 800;
        letter-spacing: 2px;
    }
    .sub-title {
        color: #8994a5;
        font-size: 0.95rem;
    }
    div[data-testid="stMetric"] {
        background-color: rgba(128,128,128,0.07);
        padding: 14px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">SLOPEWATCH</div>',
            unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Integrated Landslide Monitoring, '
    'Simulation and Geotechnical Screening System</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------------- STATION DATA ------------------------

if "station_data" not in st.session_state:
    st.session_state.station_data = {
        "Station A": {
            "location": "Upper Slope",
            "rainfall": 20,
            "moisture": 40,
            "tilt": 2.0,
            "x": 2,
            "y": 2
        },
        "Station B": {
            "location": "Middle Slope",
            "rainfall": 45,
            "moisture": 65,
            "tilt": 4.5,
            "x": 5,
            "y": 5
        },
        "Station C": {
            "location": "Lower Slope",
            "rainfall": 75,
            "moisture": 85,
            "tilt": 9.0,
            "x": 8,
            "y": 8
        }
    }

# ---------------------- RISK ENGINE -------------------------

def assess_risk(rainfall, moisture, tilt):

    score = 0

    if rainfall >= 70:
        score += 35
    elif rainfall >= 40:
        score += 20
    else:
        score += 5

    if moisture >= 80:
        score += 35
    elif moisture >= 60:
        score += 20
    else:
        score += 5

    if tilt >= 8:
        score += 30
    elif tilt >= 4:
        score += 20
    else:
        score += 5

    if score >= 75:
        status = "HIGH"
    elif score >= 45:
        status = "MODERATE"
    else:
        status = "LOW"

    return score, status


def risk_color(status):
    return {
        "HIGH": "🔴",
        "MODERATE": "🟠",
        "LOW": "🟢"
    }.get(status, "⚪")


# ---------------------- GEOTECHNICAL ENGINE ----------------

def calculate_factor_of_safety(
    cohesion,
    friction_angle,
    unit_weight,
    slope_angle,
    soil_depth,
    pore_pressure
):
    """
    Illustrative infinite-slope screening equation:

    FS = [c' + (gamma*z*cos²(beta) - u)*tan(phi')]
         / [gamma*z*sin(beta)*cos(beta)]

    Assumes a simplified planar failure surface parallel
    to the slope. This is not a site-specific design model.
    """

    beta = math.radians(slope_angle)
    phi = math.radians(friction_angle)

    denominator = (
        unit_weight
        * soil_depth
        * math.sin(beta)
        * math.cos(beta)
    )

    if denominator <= 0:
        return None

    normal_stress = (
        unit_weight
        * soil_depth
        * (math.cos(beta) ** 2)
    )

    effective_normal_stress = normal_stress - pore_pressure

    numerator = (
        cohesion
        + effective_normal_stress * math.tan(phi)
    )

    return numerator / denominator


def get_fos_interpretation(fos):

    if fos is None:
        return "Unable to calculate", "⚪"

    if fos < 1.0:
        return "Below unity", "🔴"
    elif fos < 1.5:
        return "Screening caution range", "🟠"
    else:
        return "Above illustrative screening threshold", "🟢"


def calculate_geotechnical_conditions(
    slope_angle,
    saturation,
    rainfall,
    pore_pressure
):

    conditions = {}

    if slope_angle < 20:
        conditions["Slope Geometry"] = "Gentle"
    elif slope_angle < 35:
        conditions["Slope Geometry"] = "Moderate"
    else:
        conditions["Slope Geometry"] = "Steep"

    if saturation < 30:
        conditions["Soil Saturation"] = "Low"
    elif saturation < 70:
        conditions["Soil Saturation"] = "Moderate"
    else:
        conditions["Soil Saturation"] = "High"

    if rainfall < 30:
        conditions["Rainfall Influence"] = "Low"
    elif rainfall < 70:
        conditions["Rainfall Influence"] = "Moderate"
    else:
        conditions["Rainfall Influence"] = "High"

    if pore_pressure < 10:
        conditions["Pore-Water Pressure"] = "Low"
    elif pore_pressure < 30:
        conditions["Pore-Water Pressure"] = "Moderate"
    else:
        conditions["Pore-Water Pressure"] = "High"

    return conditions


# ---------------------- SIDEBAR -----------------------------

st.sidebar.title("CONTROL PANEL")

page = st.sidebar.radio(
    "System Navigation",
    [
        "Overview",
        "Monitoring Stations",
        "Analytics",
        "Alert Centre",
        "3D Terrain",
        "Simulation Lab",
        "Geotechnical Model"
    ]
)

st.sidebar.divider()
st.sidebar.subheader("Sensor Simulation")

for name, data in st.session_state.station_data.items():

    with st.sidebar.expander(name):

        data["rainfall"] = st.slider(
            "Rainfall (mm/hr)",
            min_value=0,
            max_value=150,
            value=int(data["rainfall"]),
            key=f"{name}_rainfall"
        )

        data["moisture"] = st.slider(
            "Soil Moisture (%)",
            min_value=0,
            max_value=100,
            value=int(data["moisture"]),
            key=f"{name}_moisture"
        )

        data["tilt"] = st.slider(
            "Tilt (degrees)",
            min_value=0.0,
            max_value=20.0,
            value=float(data["tilt"]),
            key=f"{name}_tilt"
        )

# ---------------------- PROCESS STATION DATA ---------------

station_results = {}

for name, data in st.session_state.station_data.items():

    score, status = assess_risk(
        data["rainfall"],
        data["moisture"],
        data["tilt"]
    )

    station_results[name] = {
        "score": score,
        "status": status
    }

station_df = pd.DataFrame([
    {
        "Station": name,
        "Location": data["location"],
        "Rainfall": data["rainfall"],
        "Soil Moisture": data["moisture"],
        "Tilt": data["tilt"],
        "Risk Score": station_results[name]["score"],
        "Risk Level": station_results[name]["status"]
    }
    for name, data in st.session_state.station_data.items()
])

high_count = sum(
    r["status"] == "HIGH" for r in station_results.values()
)
moderate_count = sum(
    r["status"] == "MODERATE" for r in station_results.values()
)
low_count = sum(
    r["status"] == "LOW" for r in station_results.values()
)

# ============================================================
# 1. OVERVIEW
# ============================================================

if page == "Overview":

    st.header("System Overview")

    st.write(
        "Central monitoring interface for environmental sensor "
        "conditions and illustrative landslide risk assessment."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Monitoring Stations", len(station_results))
    c2.metric("High Risk", high_count)
    c3.metric("Moderate Risk", moderate_count)
    c4.metric("Low Risk", low_count)

    st.divider()

    st.subheader("Monitoring Network")

    for name, data in st.session_state.station_data.items():

        result = station_results[name]

        with st.container(border=True):

            left, middle, right = st.columns([2, 1, 1])

            left.subheader(name)
            left.write(data["location"])

            middle.metric(
                "Risk Score",
                f'{result["score"]}/100'
            )

            right.metric(
                "Classification",
                result["status"],
                delta=None
            )

            st.progress(result["score"] / 100)

            a, b, c = st.columns(3)

            a.write(f'Rainfall: **{data["rainfall"]} mm/hr**')
            b.write(f'Moisture: **{data["moisture"]}%**')
            c.write(f'Tilt: **{data["tilt"]}°**')

    st.divider()

    st.subheader("Network Risk Distribution")

    distribution = pd.DataFrame({
        "Risk Level": ["High", "Moderate", "Low"],
        "Stations": [high_count, moderate_count, low_count]
    })

    fig = px.pie(
        distribution,
        names="Risk Level",
        values="Stations",
        hole=0.55
    )

    fig.update_layout(height=350)

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "All station readings are simulated. Risk scores are "
        "illustrative rule-based indicators, not validated "
        "landslide probabilities."
    )


# ============================================================
# 2. MONITORING STATIONS
# ============================================================

elif page == "Monitoring Stations":

    st.header("Monitoring Station Network")

    st.write(
        "Individual station-level environmental readings "
        "and current rule-based classifications."
    )

    for name, data in st.session_state.station_data.items():

        result = station_results[name]

        with st.container(border=True):

            st.subheader(name)
            st.caption(data["location"])

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("Rainfall", f'{data["rainfall"]} mm/hr')
            c2.metric("Moisture", f'{data["moisture"]}%')
            c3.metric("Tilt", f'{data["tilt"]}°')
            c4.metric(
                "Risk Score",
                f'{result["score"]}/100'
            )

            st.write(
                f'Classification: {risk_color(result["status"])} '
                f'**{result["status"]}**'
            )

            st.progress(result["score"] / 100)

    st.divider()

    st.subheader("Station Data Table")

    st.dataframe(
        station_df,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# 3. ANALYTICS
# ============================================================

elif page == "Analytics":

    st.header("Environmental Data Analytics")

    st.write(
        "Compare simulated sensor readings across the monitoring network."
    )

    st.subheader("Station Data")

    st.dataframe(
        station_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    chart_options = [
        "Rainfall",
        "Soil Moisture",
        "Tilt",
        "Risk Score"
    ]

    selected_chart = st.selectbox(
        "Select parameter to compare",
        chart_options
    )

    fig = px.bar(
        station_df,
        x="Station",
        y=selected_chart,
        color="Station",
        text=selected_chart,
        title=f"{selected_chart} Comparison"
    )

    fig.update_layout(height=420)

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Environmental Parameter Trends")

    fig2 = go.Figure()

    fig2.add_trace(go.Scatter(
        x=station_df["Station"],
        y=station_df["Rainfall"],
        mode="lines+markers",
        name="Rainfall"
    ))

    fig2.add_trace(go.Scatter(
        x=station_df["Station"],
        y=station_df["Soil Moisture"],
        mode="lines+markers",
        name="Soil Moisture"
    ))

    fig2.add_trace(go.Scatter(
        x=station_df["Station"],
        y=station_df["Tilt"],
        mode="lines+markers",
        name="Tilt"
    ))

    fig2.update_layout(
        height=420,
        title="Environmental Parameter Comparison",
        xaxis_title="Monitoring Station",
        yaxis_title="Reading"
    )

    st.plotly_chart(fig2, use_container_width=True)


# ============================================================
# 4. ALERT CENTRE
# ============================================================

elif page == "Alert Centre":

    st.header("Alert and Notification Centre")

    st.write(
        "Automatic classification of station readings "
        "using the demonstration risk engine."
    )

    if high_count > 0:

        st.error("HIGH RISK CLASSIFICATION")

        for name, result in station_results.items():

            if result["status"] == "HIGH":

                st.write(
                    f'🔴 **{name}** — Risk score: '
                    f'{result["score"]}/100'
                )

    if moderate_count > 0:

        st.warning("MODERATE RISK CLASSIFICATION")

        for name, result in station_results.items():

            if result["status"] == "MODERATE":

                st.write(
                    f'🟠 **{name}** — Risk score: '
                    f'{result["score"]}/100'
                )

    if low_count > 0:

        st.success("LOW RISK CLASSIFICATION")

        for name, result in station_results.items():

            if result["status"] == "LOW":

                st.write(
                    f'🟢 **{name}** — Risk score: '
                    f'{result["score"]}/100'
                )

    st.divider()

    st.subheader("Alert Summary")

    alert_df = station_df[
        ["Station", "Rainfall", "Soil Moisture",
         "Tilt", "Risk Score", "Risk Level"]
    ]

    st.dataframe(
        alert_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "These are simulated alerts for demonstration purposes. "
        "They are not official emergency warnings."
    )


# ============================================================
# 5. 3D TERRAIN
# ============================================================

elif page == "3D Terrain":

    st.header("Interactive 3D Terrain Model")

    st.write(
        "Procedurally generated mountainous landscape "
        "with virtual monitoring station locations."
    )

    x = np.linspace(0, 10, 100)
    y = np.linspace(0, 10, 100)

    X, Y = np.meshgrid(x, y)

    Z = (
        5 * np.exp(-((X - 3) ** 2 + (Y - 5) ** 2) / 8)
        + 7 * np.exp(-((X - 7) ** 2 + (Y - 7) ** 2) / 6)
        + 4 * np.exp(-((X - 5) ** 2 + (Y - 2) ** 2) / 5)
        + 0.8 * np.sin(X * 1.5)
        + 0.7 * np.cos(Y * 1.3)
    )

    fig = go.Figure()

    fig.add_trace(go.Surface(
        x=X,
        y=Y,
        z=Z,
        colorscale="Earth",
        colorbar=dict(title="Relative Elevation"),
        opacity=0.95,
        name="Terrain"
    ))

    for name, data in st.session_state.station_data.items():

        ix = np.abs(x - data["x"]).argmin()
        iy = np.abs(y - data["y"]).argmin()

        station_elevation = Z[iy, ix] + 0.2

        result = station_results[name]

        marker_color = {
            "HIGH": "red",
            "MODERATE": "orange",
            "LOW": "green"
        }[result["status"]]

        fig.add_trace(go.Scatter3d(
            x=[data["x"]],
            y=[data["y"]],
            z=[station_elevation],
            mode="markers+text",
            marker=dict(
                size=8,
                color=marker_color
            ),
            text=[name],
            textposition="top center",
            name=name
        ))

    fig.update_layout(
        height=700,
        scene=dict(
            xaxis_title="Horizontal Distance",
            yaxis_title="Horizontal Distance",
            zaxis_title="Relative Elevation",
            aspectratio=dict(x=1, y=1, z=0.65)
        ),
        margin=dict(l=0, r=0, b=0, t=35)
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "This is a simulated terrain surface. It is not derived "
        "from actual elevation data or a geographical DEM."
    )


# ============================================================
# 6. SIMULATION LAB
# ============================================================

elif page == "Simulation Lab":

    st.header("Environmental Simulation Lab")

    st.write(
        "Change environmental conditions to study how the "
        "demonstration risk engine responds."
    )

    selected_station = st.selectbox(
        "Choose monitoring station",
        list(st.session_state.station_data.keys())
    )

    baseline = st.session_state.station_data[selected_station]

    baseline_score, baseline_status = assess_risk(
        baseline["rainfall"],
        baseline["moisture"],
        baseline["tilt"]
    )

    st.subheader("Baseline Conditions")

    c1, c2, c3 = st.columns(3)

    c1.metric("Rainfall", f'{baseline["rainfall"]} mm/hr')
    c2.metric("Moisture", f'{baseline["moisture"]}%')
    c3.metric("Tilt", f'{baseline["tilt"]}°')

    st.divider()

    st.subheader("Scenario Configuration")

    rainfall = st.slider(
        "Scenario Rainfall (mm/hr)",
        0, 150,
        int(baseline["rainfall"]),
        key="sim_rainfall"
    )

    moisture = st.slider(
        "Scenario Soil Moisture (%)",
        0, 100,
        int(baseline["moisture"]),
        key="sim_moisture"
    )

    tilt = st.slider(
        "Scenario Tilt (degrees)",
        0.0, 20.0,
        float(baseline["tilt"]),
        key="sim_tilt"
    )

    scenario_score, scenario_status = assess_risk(
        rainfall,
        moisture,
        tilt
    )

    st.divider()

    st.subheader("Scenario Assessment")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("### Baseline")

        st.metric(
            "Risk Score",
            f"{baseline_score}/100"
        )

        st.write(
            f"{risk_color(baseline_status)} {baseline_status}"
        )

        st.progress(baseline_score / 100)

    with c2:

        st.markdown("### Scenario")

        st.metric(
            "Risk Score",
            f"{scenario_score}/100",
            delta=scenario_score - baseline_score
        )

        st.write(
            f"{risk_color(scenario_status)} {scenario_status}"
        )

        st.progress(scenario_score / 100)

    comparison = pd.DataFrame({
        "Parameter": [
            "Rainfall",
            "Soil Moisture",
            "Tilt",
            "Risk Score"
        ],
        "Baseline": [
            baseline["rainfall"],
            baseline["moisture"],
            baseline["tilt"],
            baseline_score
        ],
        "Scenario": [
            rainfall,
            moisture,
            tilt,
            scenario_score
        ]
    })

    st.subheader("Baseline vs Scenario")

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Scenario values are simulated. The risk score is "
        "an illustrative rule-based output, not a prediction."
    )


# ============================================================
# 7. GEOTECHNICAL MODEL
# ============================================================

elif page == "Geotechnical Model":

    st.header("Geotechnical Stability Screening")

    st.write(
        "Explore how slope geometry, soil strength and "
        "pore-water pressure influence a simplified "
        "infinite-slope stability calculation."
    )

    st.info(
        "This is an educational screening model. It uses "
        "user-supplied parameters and simplified assumptions. "
        "It is not a validated site investigation, engineering "
        "design, or emergency warning system."
    )

    st.subheader("1. Slope Geometry")

    c1, c2 = st.columns(2)

    with c1:

        slope_angle = st.slider(
            "Slope Angle (degrees)",
            min_value=5,
            max_value=60,
            value=30,
            key="geo_slope"
        )

        soil_depth = st.slider(
            "Soil Layer Depth (m)",
            min_value=0.5,
            max_value=5.0,
            value=2.0,
            step=0.1,
            key="geo_depth"
        )

    with c2:

        rainfall = st.slider(
            "Rainfall (mm/hr)",
            min_value=0,
            max_value=150,
            value=45,
            key="geo_rainfall"
        )

        saturation = st.slider(
            "Soil Saturation (%)",
            min_value=0,
            max_value=100,
            value=60,
            key="geo_saturation"
        )

    st.divider()

    st.subheader("2. Soil Properties")

    c1, c2 = st.columns(2)

    with c1:

        cohesion = st.slider(
            "Effective Cohesion (kPa)",
            min_value=0.0,
            max_value=50.0,
            value=12.0,
            step=0.5,
            key="geo_cohesion"
        )

        friction_angle = st.slider(
            "Effective Friction Angle (degrees)",
            min_value=15,
            max_value=45,
            value=30,
            key="geo_friction"
        )

    with c2:

        unit_weight = st.slider(
            "Soil Unit Weight (kN/m³)",
            min_value=14.0,
            max_value=22.0,
            value=18.0,
            step=0.5,
            key="geo_unit_weight"
        )

        pore_pressure = st.slider(
            "Pore-Water Pressure at Slip Plane (kPa)",
            min_value=0.0,
            max_value=100.0,
            value=10.0,
            step=1.0,
            key="geo_pressure"
        )

    st.caption(
        "Pore-water pressure is an independent input. "
        "It is not interchangeable with soil moisture."
    )

    st.divider()

    st.subheader("3. Geotechnical Calculation")

    fos = calculate_factor_of_safety(
        cohesion,
        friction_angle,
        unit_weight,
        slope_angle,
        soil_depth,
        pore_pressure
    )

    if fos is not None and math.isfinite(fos):

        interpretation, indicator = get_fos_interpretation(fos)

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Calculated Factor of Safety",
            f"{fos:.3f}"
        )

        c2.metric(
            "Slope Angle",
            f"{slope_angle}°"
        )

        c3.metric(
            "Pore-Water Pressure",
            f"{pore_pressure:.1f} kPa"
        )

        st.subheader("Screening Interpretation")

        st.write(f"{indicator} **{interpretation}**")

        if fos < 1.0:
            st.error(
                "The simplified calculation gives a Factor of "
                "Safety below unity. This is a screening result "
                "under the selected assumptions, not a diagnosis "
                "of an actual slope."
            )

        elif fos < 1.5:
            st.warning(
                "The result is within an illustrative caution "
                "range. A qualified geotechnical assessment "
                "would be needed for any real slope."
            )

        else:
            st.success(
                "The result is above the illustrative 1.5 "
                "screening reference. This does not establish "
                "that a real slope is safe."
            )

        st.divider()

        st.subheader("4. Environmental Conditions")

        conditions = calculate_geotechnical_conditions(
            slope_angle,
            saturation,
            rainfall,
            pore_pressure
        )

        condition_df = pd.DataFrame({
            "Parameter": list(conditions.keys()),
            "Assessment": list(conditions.values())
        })

        st.dataframe(
            condition_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("5. Factor of Safety Sensitivity")

        pressure_values = np.linspace(
            0,
            100,
            51
        )

        fos_values = []

        for pressure in pressure_values:

            value = calculate_factor_of_safety(
                cohesion,
                friction_angle,
                unit_weight,
                slope_angle,
                soil_depth,
                pressure
            )

            fos_values.append(value)

        sensitivity_df = pd.DataFrame({
            "Pore-Water Pressure (kPa)": pressure_values,
            "Factor of Safety": fos_values
        })

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=sensitivity_df["Pore-Water Pressure (kPa)"],
            y=sensitivity_df["Factor of Safety"],
            mode="lines",
            name="Factor of Safety"
        ))

        fig.add_hline(
            y=1.0,
            line_dash="dash",
            annotation_text="FS = 1.0"
        )

        fig.add_hline(
            y=1.5,
            line_dash="dot",
            annotation_text="Illustrative FS = 1.5"
        )

        fig.update_layout(
            title="Effect of Pore-Water Pressure",
            xaxis_title="Pore-Water Pressure (kPa)",
            yaxis_title="Calculated Factor of Safety",
            height=450
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.error(
            "The selected inputs do not allow a valid calculation."
        )

    st.divider()

    st.subheader("6. Model Equation")

    st.latex(
        r"FS = \frac{c' + "
        r"(\gamma z\cos^2\beta-u)\tan\phi'}"
        r"{\gamma z\sin\beta\cos\beta}"
    )

    st.write(
        "**Where:**"
    )

    st.markdown("""
    - \(c'\): Effective soil cohesion
    - \(\phi'\): Effective angle of internal friction
    - \(\gamma\): Soil unit weight
    - \(z\): Soil layer depth
    - \(\beta\): Slope angle
    - \(u\): Pore-water pressure at the assumed slip plane
    - \(FS\): Factor of Safety
    """)

    st.caption(
        "The model assumes a simplified planar failure surface "
        "parallel to the slope. It does not represent complex "
        "geology, layered soil, transient groundwater, seismic "
        "loading, three-dimensional effects, or validated "
        "site-specific boundary conditions."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "SLOPEWATCH | Prototype Demonstration | "
    "Sensor readings and terrain are simulated unless "
    "explicitly identified otherwise."
)
