"""
Food Delivery Analysis - SaaS-style Dashboard
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="DeliveryIQ | Food Delivery Analytics",
    page_icon="🍔",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM CSS (SaaS look)
# ============================================================
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
    }
    .hero-container {
        padding: 2.5rem 2rem;
        border-radius: 20px;
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #ec4899 100%);
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(99, 102, 241, 0.3);
    }
    .hero-title {
        font-size: 2.6rem;
        font-weight: 800;
        color: white;
        margin-bottom: 0.3rem;
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-size: 1.1rem;
        color: rgba(255,255,255,0.9);
        font-weight: 400;
        max-width: 700px;
        line-height: 1.6;
    }
    .hero-badge {
        display: inline-block;
        background: rgba(255,255,255,0.2);
        color: white;
        padding: 0.3rem 0.9rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin-bottom: 1rem;
        backdrop-filter: blur(10px);
    }
    div[data-testid="stMetric"] {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        padding: 1.2rem;
        border-radius: 16px;
        backdrop-filter: blur(10px);
    }
    div[data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
        font-weight: 600;
    }
    div[data-testid="stMetricValue"] {
        color: #f8fafc !important;
    }
    .section-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #f8fafc;
        margin-top: 1.5rem;
        margin-bottom: 0.8rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .insight-card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-left: 4px solid #8b5cf6;
        padding: 1.2rem 1.4rem;
        border-radius: 12px;
        margin-bottom: 0.8rem;
        color: #e2e8f0;
    }
    .insight-card b {
        color: #c4b5fd;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255,255,255,0.03);
        padding: 6px;
        border-radius: 14px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 18px;
        color: #94a3b8;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white !important;
    }
    .stChatMessage {
        background: rgba(255,255,255,0.04);
        border-radius: 14px;
        border: 1px solid rgba(255,255,255,0.08);
    }
    p, span, label, .stMarkdown {
        color: #e2e8f0;
    }
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
    }
    /* Sidebar - stronger fix */
    [data-testid="stSidebar"] {
        background-color: #1e293b !important;
    }
    [data-testid="stSidebar"] > div {
        background-color: #1e293b !important;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] div {
        color: #f1f5f9 !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# HERO SECTION
# ============================================================
st.markdown("""
<div class="hero-container">
    <div class="hero-badge">⚡ Powered by Python, Pandas &amp; Data Insights</div>
    <div class="hero-title">🍔 DeliveryIQ Analytics</div>
    <div class="hero-subtitle">
        Turning 38,000+ food delivery records into clear, actionable business decisions.
        Explore how traffic, weather, and delivery batching affect performance across the delivery network.
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================================
# LOAD & CLEAN DATA (cached so it only runs once)
# ============================================================
@st.cache_data
def load_data():
    df = pd.read_csv("food_delivery_dataset.csv")
    df["Delivery_person_Age"] = df["Delivery_person_Age"].fillna(df["Delivery_person_Age"].median())
    df["Delivery_person_Ratings"] = df["Delivery_person_Ratings"].fillna(df["Delivery_person_Ratings"].median())
    df = df.dropna(subset=["Time_Orderd"])
    df = df.rename(columns={"Time_taken (min)": "Time_taken_min"})
    return df

df = load_data()

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("### 📦 About this project")
    st.markdown(
        "This dashboard analyzes food delivery performance data to uncover "
        "what really drives delivery delays — traffic, weather, distance, "
        "and delivery batching — with no machine learning, just data science."
    )
    st.markdown("---")
    st.markdown("### 📊 Snapshot")
    st.metric("Total Deliveries", f"{len(df):,}")
    st.metric("Avg Delivery Time", f"{df['Time_taken_min'].mean():.1f} min")
    st.metric("Avg Distance", f"{df['distance_km'].mean():.1f} km")
    st.metric("Avg Rider Rating", f"{df['Delivery_person_Ratings'].mean():.2f} ⭐")
    st.markdown("---")
    st.caption("Built for the Food Delivery Analytics Hackathon 🏆")

# ============================================================
# TOP METRIC ROW
# ============================================================
col1, col2, col3, col4 = st.columns(4)
col1.metric("🚚 Total Deliveries", f"{len(df):,}")
col2.metric("⏱️ Avg Time", f"{df['Time_taken_min'].mean():.1f} min")
col3.metric("📍 Avg Distance", f"{df['distance_km'].mean():.1f} km")
col4.metric("⭐ Avg Rating", f"{df['Delivery_person_Ratings'].mean():.2f}")

st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# TABS
# ============================================================
tab1, tab2, tab3 = st.tabs(["📈  Dashboard", "💡  Business Insights", "📋  Raw Data"])

# ===================== TAB 1: DASHBOARD =====================
with tab1:
    st.markdown('<div class="section-title">🚦 What slows deliveries down?</div>', unsafe_allow_html=True)

    colA, colB = st.columns(2)

    with colA:
        st.markdown("**Average Delivery Time by Traffic Density**")
        traffic_avg = df.groupby("Road_traffic_density")["Time_taken_min"].mean().sort_values(ascending=False)
        fig1, ax1 = plt.subplots(figsize=(6, 4))
        fig1.patch.set_alpha(0)
        ax1.set_facecolor("none")
        ax1.bar(traffic_avg.index, traffic_avg.values, color=["#ec4899", "#8b5cf6", "#6366f1", "#38bdf8"])
        ax1.set_ylabel("Avg Delivery Time (min)", color="#e2e8f0")
        ax1.tick_params(colors="#e2e8f0")
        for spine in ax1.spines.values():
            spine.set_color("#334155")
        st.pyplot(fig1)

    with colB:
        st.markdown("**Delivery Distance vs Delivery Time**")
        fig2, ax2 = plt.subplots(figsize=(6, 4))
        fig2.patch.set_alpha(0)
        ax2.set_facecolor("none")
        ax2.scatter(df["distance_km"], df["Time_taken_min"], alpha=0.3, color="#8b5cf6")
        ax2.set_xlabel("Distance (km)", color="#e2e8f0")
        ax2.set_ylabel("Time Taken (min)", color="#e2e8f0")
        ax2.tick_params(colors="#e2e8f0")
        for spine in ax2.spines.values():
            spine.set_color("#334155")
        st.pyplot(fig2)

    st.markdown('<div class="section-title">🌩️ Worst weather + traffic combinations</div>', unsafe_allow_html=True)
    combo = df.groupby(["Weather_conditions", "Road_traffic_density"])["Time_taken_min"].mean().sort_values(ascending=False).head(10)
    combo = combo.reset_index()
    st.bar_chart(combo)

    st.markdown('<div class="section-title">📦 Effect of batching multiple deliveries</div>', unsafe_allow_html=True)
    batch_avg = df.groupby("multiple_deliveries")["Time_taken_min"].mean()
    st.bar_chart(batch_avg)

# ===================== TAB 2: BUSINESS INSIGHTS =====================
with tab2:
    st.markdown('<div class="section-title">💡 Key Business Insights</div>', unsafe_allow_html=True)

    insights = [
        ("🚦 Traffic jams add 46% more delivery time",
         "Jam traffic averages 31.4 min vs 21.5 min in low traffic. Build traffic-aware ETAs and consider alternate routing."),
        ("🌫️ Fog + Jam is the worst possible combination",
         "This combo averages 36.9 min — almost 10 minutes above the overall average. Add extra time buffers on high-risk days."),
        ("📦 Batching more than 1 order per trip hurts customers",
         "Delivery time jumps from 23.2 min (no batching) to 47.9 min (3 batched orders) — more than double."),
        ("📏 Distance matters, but it's not the main driver",
         "Distance-time correlation is only 0.32 — traffic and batching influence delivery time far more."),
        ("🧑‍✈️ Younger riders deliver faster on average",
         "Riders aged 19–25 average 23.3 min per delivery vs ~29.7 min for riders aged 30–40."),
    ]

    for title, desc in insights:
        st.markdown(f"""
        <div class="insight-card">
            <b>{title}</b><br>{desc}
        </div>
        """, unsafe_allow_html=True)

# ===================== TAB 3: RAW DATA =====================
with tab3:
    st.markdown('<div class="section-title">📋 Cleaned Dataset</div>', unsafe_allow_html=True)
    st.dataframe(df, width="stretch")