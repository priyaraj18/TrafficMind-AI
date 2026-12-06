
import streamlit as st
import pandas as pd
import plotly.express as px

from fuzzy_engine import calculate_green_time


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="TrafficMind AI",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #172337;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #263750;
}

h1, h2, h3 {
    color: white !important;
}

.stButton button {
    background-color: #16a085;
    color: white;
    border-radius: 8px;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# HEADER
# ==================================================

st.title("🚦 TrafficMind AI")

st.subheader(
    "Intelligent Traffic Signal Optimization System"
)

st.markdown(
    "### Fuzzy Logic Based Adaptive Traffic Management"
)

st.caption(
    "An intelligent four-way traffic intersection simulation"
)

st.divider()


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("⚙️ System Controls")

st.sidebar.info(
    "Adjust traffic conditions to simulate "
    "an intelligent four-way intersection."
)

st.sidebar.markdown("### About TrafficMind AI")

st.sidebar.write(
    "TrafficMind AI uses Fuzzy Logic to calculate "
    "green signal duration based on traffic density "
    "and queue length."
)

st.sidebar.success("🧠 Fuzzy Logic Engine: Active")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Soft Computing Academic Project"
)


# ==================================================
# TRAFFIC MONITORING
# ==================================================

st.header("📊 Traffic Monitoring")

directions = ["North", "East", "South", "West"]

traffic_data = {}

columns = st.columns(4)

for i, direction in enumerate(directions):

    with columns[i]:

        st.markdown(f"### {direction} Road")

        density = st.slider(
            "Traffic Density (%)",
            min_value=0,
            max_value=100,
            value=40,
            key=f"density_{direction}"
        )

        queue = st.slider(
            "Queue Length (Vehicles)",
            min_value=0,
            max_value=30,
            value=10,
            key=f"queue_{direction}"
        )

        emergency = st.checkbox(
            "Emergency Vehicle",
            key=f"emergency_{direction}"
        )

        traffic_data[direction] = {
            "density": density,
            "queue": queue,
            "emergency": emergency
        }


st.divider()


# ==================================================
# FUZZY LOGIC ENGINE
# ==================================================

st.header("🧠 AI Signal Optimization")

results = []

for direction, values in traffic_data.items():

    density = values["density"]
    queue = values["queue"]
    emergency = values["emergency"]

    # Fuzzy Logic Prediction
    fuzzy_time = calculate_green_time(
        density,
        queue
    )

    # Emergency vehicles receive priority timing
    if emergency:
        green_time = 90
        status = "EMERGENCY PRIORITY"

    else:
        green_time = fuzzy_time

        if density >= 70:
            status = "HIGH TRAFFIC"

        elif density >= 35:
            status = "MODERATE TRAFFIC"

        else:
            status = "LOW TRAFFIC"

    # Weighted Traffic Priority Score
    priority_score = (
        density * 0.65 +
        (queue / 30 * 100) * 0.35
    )

    results.append({

        "Direction": direction,
        "Density": density,
        "Queue": queue,
        "Green Time": green_time,
        "Priority Score": round(priority_score, 2),
        "Status": status,
        "Emergency": emergency

    })


df = pd.DataFrame(results)


# ==================================================
# INTELLIGENT PRIORITY SELECTION
# ==================================================

priority_road = max(
    results,
    key=lambda x: (
        x["Emergency"],
        x["Priority Score"]
    )
)

if priority_road["Emergency"]:

    st.error(
        f"🚨 Emergency Priority: "
        f"{priority_road['Direction']} Road"
    )

else:

    st.success(
        f"🏆 AI Recommended Priority: "
        f"{priority_road['Direction']} Road"
        f" | Priority Score: "
        f"{priority_road['Priority Score']}"
    )


# ==================================================
# DASHBOARD METRICS
# ==================================================

st.subheader("📌 Traffic Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Total Roads",
        "4"
    )

with col2:

    st.metric(
        "Average Green Time",
        f"{df['Green Time'].mean():.2f} sec"
    )

with col3:

    st.metric(
        "Highest Traffic",
        f"{df['Density'].max()}%"
    )

with col4:

    st.metric(
        "Emergency Vehicles",
        int(df["Emergency"].sum())
    )


st.divider()


# ==================================================
# SIGNAL TIMING RESULTS
# ==================================================

st.header("🚦 Signal Timing Results")

signal_columns = st.columns(4)

for i, row in df.iterrows():

    with signal_columns[i]:

        st.markdown(f"### {row['Direction']}")

        st.metric(
            "Green Signal",
            f"{row['Green Time']:.2f} sec"
        )

        if row["Emergency"]:

            st.error("🚨 Emergency")

        elif row["Density"] >= 70:

            st.warning("High Traffic")

        elif row["Density"] >= 35:

            st.info("Moderate Traffic")

        else:

            st.success("Low Traffic")


st.divider()


# ==================================================
# TRAFFIC ANALYTICS
# ==================================================

st.header("📈 Traffic Analytics")

chart1, chart2 = st.columns(2)


# Traffic Density Chart

with chart1:

    fig1 = px.bar(
        df,
        x="Direction",
        y="Density",
        color="Direction",
        title="Traffic Density by Road",
        labels={
            "Density": "Traffic Density (%)"
        }
    )

    fig1.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1120",
        plot_bgcolor="#0b1120",
        showlegend=False
    )

    st.plotly_chart(
        fig1,
        width="stretch"
    )


# Green Signal Time Chart

with chart2:

    fig2 = px.bar(
        df,
        x="Direction",
        y="Green Time",
        color="Direction",
        title="AI Recommended Green Signal Time",
        labels={
            "Green Time": "Green Time (Seconds)"
        }
    )

    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1120",
        plot_bgcolor="#0b1120",
        showlegend=False
    )

    st.plotly_chart(
        fig2,
        width="stretch"
    )


# ==================================================
# PRIORITY SCORE CHART
# ==================================================

st.subheader("🎯 Road Priority Comparison")

fig3 = px.bar(
    df,
    x="Direction",
    y="Priority Score",
    color="Priority Score",
    title="Weighted Traffic Priority Score",
    color_continuous_scale="Teal"
)

fig3.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0b1120",
    plot_bgcolor="#0b1120"
)

st.plotly_chart(
    fig3,
    width="stretch"
)


# ==================================================
# TRAFFIC ANALYSIS REPORT
# ==================================================

st.header("📋 Traffic Analysis Report")

st.dataframe(
    df,
    width="stretch",
    hide_index=True
)


# ==================================================
# DOWNLOAD REPORT
# ==================================================

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Traffic Report",
    data=csv_data,
    file_name="trafficmind_report.csv",
    mime="text/csv"
)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px;">

    <h3>🚦 TrafficMind AI</h3>

    <p>Intelligent Traffic Signal Optimization System</p>

    <p>Powered by Fuzzy Logic and Python</p>

    <p>Soft Computing Academic Project | 2026</p>

    </div>
    """,
    unsafe_allow_html=True
)
