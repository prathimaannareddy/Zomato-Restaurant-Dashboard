import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Zomato India Dashboard",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Dark bg */
.stApp {
    background-color: #0f0f0f;
    color: #f0ede8;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #161616;
    border-right: 1px solid #2a2a2a;
}

/* Metric cards */
[data-testid="metric-container"] {
    background: linear-gradient(135deg, #1a1a1a, #222);
    border: 1px solid #2e2e2e;
    border-radius: 12px;
    padding: 16px;
}

/* Header */
h1 { font-family: 'Syne', sans-serif !important; font-weight: 800 !important; }
h2, h3 { font-family: 'Syne', sans-serif !important; font-weight: 700 !important; }

/* Zomato red accent */
.accent { color: #E23744; }

/* Section divider */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: #888;
    text-transform: uppercase;
    letter-spacing: 3px;
    margin: 24px 0 12px 0;
    padding-bottom: 8px;
    border-bottom: 1px solid #2a2a2a;
}

/* Plotly chart bg */
.js-plotly-plot { border-radius: 12px; }

/* Remove default padding */
.block-container { padding-top: 2rem; }

/* Scrollbar */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #111; }
::-webkit-scrollbar-thumb { background: #E23744; border-radius: 4px; }
</style>
""", unsafe_allow_html=True)

# ── Plotly theme ──────────────────────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans", color="#c0b8b0"),
    title_font=dict(family="Syne", color="#f0ede8", size=15),
    colorway=["#E23744", "#FF6B6B", "#FFA07A", "#FFD700", "#98FB98", "#87CEEB", "#DDA0DD", "#F0E68C"],
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#c0b8b0")),
    margin=dict(t=50, l=10, r=10, b=10),
    xaxis=dict(gridcolor="#2a2a2a", zerolinecolor="#2a2a2a"),
    yaxis=dict(gridcolor="#2a2a2a", zerolinecolor="#2a2a2a"),
)

# ── Load data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("zomato_data.csv")
    return df

df = load_data()

# ── Sidebar filters ───────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🍽️ Zomato India")
    st.markdown("<div style='color:#888; font-size:0.8rem; margin-bottom:24px;'>Restaurant Intelligence Dashboard</div>", unsafe_allow_html=True)

    st.markdown("### Filters")

    cities = ["All Cities"] + sorted(df["city"].unique().tolist())
    selected_city = st.selectbox("📍 City", cities)

    cuisines = ["All Cuisines"] + sorted(df["cuisine"].unique().tolist())
    selected_cuisine = st.selectbox("🍜 Cuisine", cuisines)

    rest_types = ["All Types"] + sorted(df["restaurant_type"].unique().tolist())
    selected_type = st.selectbox("🏪 Restaurant Type", rest_types)

    cost_range = st.slider(
        "💰 Avg Cost for Two (₹)",
        int(df["avg_cost_for_two"].min()),
        int(df["avg_cost_for_two"].max()),
        (int(df["avg_cost_for_two"].min()), int(df["avg_cost_for_two"].max())),
        step=50
    )

    min_rating = st.slider("⭐ Minimum Rating", 1.0, 5.0, 1.0, 0.1)

    online_only = st.checkbox("🛵 Online Order Available")
    table_only = st.checkbox("📅 Table Booking Available")

    st.markdown("---")
    st.markdown("<div style='color:#555; font-size:0.75rem; text-align:center;'>Built with Streamlit + Plotly<br>Dataset: 1,200 restaurants</div>", unsafe_allow_html=True)

# ── Apply filters ─────────────────────────────────────────────────────────────
filtered = df.copy()
if selected_city != "All Cities":
    filtered = filtered[filtered["city"] == selected_city]
if selected_cuisine != "All Cuisines":
    filtered = filtered[filtered["cuisine"] == selected_cuisine]
if selected_type != "All Types":
    filtered = filtered[filtered["restaurant_type"] == selected_type]
filtered = filtered[
    (filtered["avg_cost_for_two"] >= cost_range[0]) &
    (filtered["avg_cost_for_two"] <= cost_range[1]) &
    (filtered["rating"] >= min_rating)
]
if online_only:
    filtered = filtered[filtered["online_order"] == True]
if table_only:
    filtered = filtered[filtered["book_table"] == True]

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<h1 style='font-size:2.5rem; margin-bottom:0;'>
    🍽️ Zomato <span style='color:#E23744;'>India</span> Dashboard
</h1>
<p style='color:#666; margin-top:4px; font-size:0.95rem;'>
    Explore restaurant trends, ratings, and cuisine insights across Indian cities
</p>
""", unsafe_allow_html=True)

if len(filtered) == 0:
    st.error("No restaurants match your filters. Try adjusting them!")
    st.stop()

# ── KPI Metrics ───────────────────────────────────────────────────────────────
st.markdown("<div class='section-title'>Overview</div>", unsafe_allow_html=True)
k1, k2, k3, k4, k5 = st.columns(5)

with k1:
    st.metric("🏪 Restaurants", f"{len(filtered):,}")
with k2:
    st.metric("⭐ Avg Rating", f"{filtered['rating'].mean():.2f}")
with k3:
    st.metric("💰 Avg Cost (₹)", f"{filtered['avg_cost_for_two'].mean():.0f}")
with k4:
    pct_online = filtered['online_order'].mean() * 100
    st.metric("🛵 Online Order", f"{pct_online:.0f}%")
with k5:
    pct_table = filtered['book_table'].mean() * 100
    st.metric("📅 Table Booking", f"{pct_table:.0f}%")

# ── Row 1: City distribution + Cuisine breakdown ──────────────────────────────
st.markdown("<div class='section-title'>Distribution</div>", unsafe_allow_html=True)
col1, col2 = st.columns([1.2, 1])

with col1:
    city_counts = filtered.groupby("city").size().reset_index(name="count").sort_values("count", ascending=True)
    fig = px.bar(
        city_counts, x="count", y="city", orientation="h",
        title="Restaurants by City",
        color="count", color_continuous_scale=["#3a0010", "#E23744", "#ff8a94"],
    )
    fig.update_layout(**PLOTLY_LAYOUT, coloraxis_showscale=False, height=350)
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    cuisine_counts = filtered.groupby("cuisine").size().reset_index(name="count").sort_values("count", ascending=False).head(8)
    fig = px.pie(
        cuisine_counts, values="count", names="cuisine",
        title="Top Cuisines",
        hole=0.55,
        color_discrete_sequence=px.colors.sequential.RdBu_r,
    )
    fig.update_layout(**PLOTLY_LAYOUT, height=350)
    fig.update_traces(textinfo="percent", textfont_size=11)
    st.plotly_chart(fig, use_container_width=True)

# ── Row 2: Rating distribution + Cost vs Rating scatter ──────────────────────
st.markdown("<div class='section-title'>Ratings & Pricing</div>", unsafe_allow_html=True)
col3, col4 = st.columns([1, 1.3])

with col3:
    fig = px.histogram(
        filtered, x="rating", nbins=25,
        title="Rating Distribution",
        color_discrete_sequence=["#E23744"],
    )
    fig.update_layout(**PLOTLY_LAYOUT, height=320, bargap=0.05)
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(fig, use_container_width=True)

with col4:
    sample = filtered.sample(min(500, len(filtered)), random_state=1)
    fig = px.scatter(
        sample, x="avg_cost_for_two", y="rating",
        color="cuisine", size="votes",
        hover_data=["name", "city", "restaurant_type"],
        title="Cost vs Rating (bubble = votes)",
        opacity=0.75,
        size_max=30,
    )
    fig.update_layout(**PLOTLY_LAYOUT, height=320, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

# ── Row 3: Restaurant type + Avg rating by cuisine ───────────────────────────
st.markdown("<div class='section-title'>Restaurant Types & Cuisine Quality</div>", unsafe_allow_html=True)
col5, col6 = st.columns([1, 1.2])

with col5:
    type_counts = filtered.groupby("restaurant_type").size().reset_index(name="count").sort_values("count", ascending=False)
    fig = px.bar(
        type_counts, x="restaurant_type", y="count",
        title="Restaurant Types",
        color="count", color_continuous_scale=["#1a0005", "#E23744"],
    )
    fig.update_layout(**PLOTLY_LAYOUT, height=320, coloraxis_showscale=False, xaxis_tickangle=-30)
    fig.update_traces(marker_line_width=0)
    st.plotly_chart(fig, use_container_width=True)

with col6:
    cuisine_rating = (
        filtered.groupby("cuisine")["rating"]
        .agg(["mean", "count"])
        .reset_index()
        .query("count >= 5")
        .sort_values("mean", ascending=True)
        .rename(columns={"mean": "avg_rating", "count": "num_restaurants"})
    )
    fig = px.bar(
        cuisine_rating, x="avg_rating", y="cuisine", orientation="h",
        title="Avg Rating by Cuisine",
        color="avg_rating",
        color_continuous_scale=["#3a0010", "#E23744", "#ffd700"],
        range_x=[cuisine_rating["avg_rating"].min() - 0.2, 5],
        text="avg_rating",
    )
    fig.update_traces(texttemplate="%{text:.2f}", textposition="outside", marker_line_width=0)
    fig.update_layout(**PLOTLY_LAYOUT, height=320, coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

# ── Row 4: Heatmap - City x Cuisine avg rating ───────────────────────────────
st.markdown("<div class='section-title'>City × Cuisine Heatmap</div>", unsafe_allow_html=True)

pivot = (
    filtered.groupby(["city", "cuisine"])["rating"]
    .mean()
    .unstack(fill_value=None)
)

fig = go.Figure(data=go.Heatmap(
    z=pivot.values,
    x=pivot.columns.tolist(),
    y=pivot.index.tolist(),
    colorscale=[[0, "#1a0005"], [0.5, "#E23744"], [1, "#ffd700"]],
    text=np.round(pivot.values, 1),
    texttemplate="%{text}",
    textfont=dict(size=10, color="white"),
    hoverongaps=False,
    colorbar=dict(tickfont=dict(color="#c0b8b0")),
))
fig.update_layout(
    **{k: v for k, v in PLOTLY_LAYOUT.items() if k not in ["xaxis", "yaxis"]},
    title="Average Rating — City × Cuisine",
    height=360,
    xaxis=dict(tickangle=-35, tickfont=dict(size=11), gridcolor="#2a2a2a"),
    yaxis=dict(tickfont=dict(size=11), gridcolor="#2a2a2a"),
)
st.plotly_chart(fig, use_container_width=True)

# ── Row 5: Top rated restaurants table ───────────────────────────────────────
st.markdown("<div class='section-title'>Top Restaurants</div>", unsafe_allow_html=True)

top = (
    filtered[filtered["votes"] >= 100]
    .sort_values(["rating", "votes"], ascending=[False, False])
    .head(10)[["name", "city", "area", "cuisine", "restaurant_type", "avg_cost_for_two", "rating", "votes"]]
    .rename(columns={
        "name": "Name", "city": "City", "area": "Area", "cuisine": "Cuisine",
        "restaurant_type": "Type", "avg_cost_for_two": "Cost (₹)", "rating": "Rating ⭐", "votes": "Votes"
    })
    .reset_index(drop=True)
)
top.index = top.index + 1

st.dataframe(
    top.style.background_gradient(subset=["Rating ⭐"], cmap="RdYlGn")
             .format({"Cost (₹)": "₹{:,.0f}", "Rating ⭐": "{:.1f}", "Votes": "{:,}"}),
    use_container_width=True,
    height=380,
)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; color:#333; font-size:0.8rem; margin-top:40px; padding-top:20px; border-top:1px solid #1e1e1e;'>
    Built with ❤️ using Streamlit + Plotly · Data: 1,200 Indian Restaurants
</div>
""", unsafe_allow_html=True)
