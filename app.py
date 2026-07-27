import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
import random
import os

st.set_page_config(
    page_title="Freelance Analytics",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', system-ui, sans-serif !important;
    }

    .stApp {
        background: #0f1117 !important;
    }

    .modern-header {
        text-align: center;
        padding: 2.5rem 0 2rem;
        margin-bottom: 1rem;
    }
    .modern-header h1 {
        font-size: clamp(2rem, 5vw, 3.2rem);
        font-weight: 800;
        letter-spacing: -0.03em;
        margin: 0;
        background: linear-gradient(135deg, #f1f5f9 0%, #a78bfa 50%, #60a5fa 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        background-size: 200% 200%;
        animation: gradientShift 6s ease infinite;
    }
    @keyframes gradientShift {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    .modern-header p {
        color: #64748b;
        font-size: 1rem;
        margin-top: 0.75rem;
        max-width: 480px;
        margin-left: auto;
        margin-right: auto;
        line-height: 1.6;
    }

    .glass-card {
        background: rgba(22, 25, 34, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 24px;
        position: relative;
        overflow: hidden;
        transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
        backdrop-filter: blur(10px);
    }
    .glass-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 3px;
        background: linear-gradient(90deg, #8b5cf6, #6366f1, #3b82f6);
        opacity: 0;
        transition: opacity 0.35s ease;
    }
    .glass-card:hover {
        transform: translateY(-3px);
        border-color: rgba(139, 92, 246, 0.2);
        box-shadow: 0 8px 32px rgba(0,0,0,0.4), 0 0 40px rgba(139,92,246,0.08);
    }
    .glass-card:hover::before {
        opacity: 1;
    }
    .kpi-icon {
        width: 40px;
        height: 40px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.25rem;
        margin-bottom: 12px;
    }
    .kpi-icon.purple { background: rgba(139,92,246,0.12); }
    .kpi-icon.blue { background: rgba(59,130,246,0.12); }
    .kpi-icon.green { background: rgba(34,197,94,0.12); }
    .kpi-icon.orange { background: rgba(245,158,11,0.12); }
    .kpi-value {
        font-size: 2rem;
        font-weight: 800;
        color: #f1f5f9;
        line-height: 1.2;
        letter-spacing: -0.02em;
    }
    .kpi-label {
        color: #64748b;
        font-size: 0.8rem;
        margin-top: 4px;
        font-weight: 500;
    }
    .kpi-change {
        display: inline-flex;
        align-items: center;
        gap: 4px;
        margin-top: 10px;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 100px;
        background: rgba(34,197,94,0.08);
        color: #22c55e;
    }

    .filter-bar {
        background: rgba(22, 25, 34, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(10px);
    }

    .section-title {
        color: #f1f5f9;
        font-size: 1rem;
        font-weight: 700;
        margin: 1.5rem 0 1rem;
        display: flex;
        align-items: center;
        gap: 10px;
        letter-spacing: -0.01em;
    }
    .section-title::before {
        content: '';
        width: 4px;
        height: 18px;
        background: linear-gradient(180deg, #8b5cf6, #6366f1);
        border-radius: 2px;
    }

    .chart-box {
        background: rgba(22, 25, 34, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 20px;
        transition: border-color 0.3s ease;
        backdrop-filter: blur(10px);
    }
    .chart-box:hover {
        border-color: rgba(139, 92, 246, 0.15);
    }
    .chart-header {
        margin-bottom: 12px;
    }
    .chart-title {
        font-size: 0.9rem;
        font-weight: 600;
        color: #f1f5f9;
    }
    .chart-subtitle {
        font-size: 0.75rem;
        color: #475569;
        margin-top: 2px;
    }

    .modern-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.875rem;
        border-radius: 12px;
        overflow: hidden;
    }
    .modern-table thead {
        background: #161922;
    }
    .modern-table th {
        color: #64748b;
        font-weight: 600;
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        padding: 14px 16px;
        text-align: left;
        border-bottom: 1px solid rgba(255,255,255,0.06);
    }
    .modern-table td {
        color: #94a3b8;
        padding: 12px 16px;
        border-bottom: 1px solid rgba(255,255,255,0.04);
        transition: all 0.2s ease;
    }
    .modern-table tbody tr {
        transition: background 0.2s ease;
    }
    .modern-table tbody tr:hover {
        background: rgba(255,255,255,0.02);
    }
    .modern-table tbody tr:hover td {
        color: #f1f5f9;
    }
    .modern-table td:first-child {
        font-weight: 700;
        color: #f1f5f9;
        font-variant-numeric: tabular-nums;
    }
    .modern-table td:nth-child(4) {
        font-weight: 600;
        color: #f1f5f9;
    }

    .badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 4px 10px;
        border-radius: 100px;
        font-size: 0.7rem;
        font-weight: 600;
    }
    .badge::before {
        content: '';
        width: 6px;
        height: 6px;
        border-radius: 50%;
    }
    .badge-done { background: rgba(34,197,94,0.1); color: #22c55e; }
    .badge-done::before { background: #22c55e; }
    .badge-open { background: rgba(139,92,246,0.1); color: #a78bfa; }
    .badge-open::before { background: #a78bfa; }
    .badge-progress { background: rgba(245,158,11,0.1); color: #f59e0b; }
    .badge-progress::before { background: #f59e0b; }
    .badge-closed { background: rgba(100,116,139,0.1); color: #64748b; }
    .badge-closed::before { background: #64748b; }

    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: rgba(22, 25, 34, 0.7);
        border-radius: 12px;
        padding: 4px;
        border: 1px solid rgba(255,255,255,0.06);
    }
    .stTabs [data-baseweb="tab"] {
        color: #64748b !important;
        font-weight: 600;
        font-size: 0.8rem;
        letter-spacing: 0.03em;
        border-radius: 8px;
        padding: 10px 24px;
        border: none !important;
        transition: all 0.2s ease;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #94a3b8 !important;
        background: rgba(255,255,255,0.03);
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #8b5cf6, #7c3aed) !important;
        color: #ffffff !important;
        box-shadow: 0 0 20px rgba(139,92,246,0.2);
    }

    .stDownloadButton button {
        background: linear-gradient(135deg, #8b5cf6, #7c3aed) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 12px 28px !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.02em !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 0 20px rgba(139,92,246,0.15) !important;
    }
    .stDownloadButton button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 0 30px rgba(139,92,246,0.25) !important;
    }

    div[data-baseweb="select"] > div {
        background: #0f1117 !important;
        border-color: rgba(255,255,255,0.08) !important;
        border-radius: 10px !important;
    }
    div[data-baseweb="select"] > div:hover {
        border-color: rgba(139,92,246,0.4) !important;
    }

    div[data-testid="stDateInput"] input {
        background: #0f1117 !important;
        border-color: rgba(255,255,255,0.08) !important;
        border-radius: 10px !important;
        color: #f1f5f9 !important;
    }
    div[data-testid="stDateInput"] input:focus {
        border-color: #8b5cf6 !important;
        box-shadow: 0 0 0 3px rgba(139,92,246,0.15) !important;
    }

    .footer-text {
        text-align: center;
        color: #334155;
        font-size: 0.7rem;
        padding: 2.5rem 0 1rem;
        letter-spacing: 0.08em;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    csv_path = "data/orders.csv"
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df["date"] = pd.to_datetime(df["date"])
        return df
    np.random.seed(42)
    random.seed(42)
    n = 500
    platforms = ["FL.ru", "Kwork", "Upwork", "Fiverr"]
    categories = ["Web Development", "Design", "Copywriting", "SEO", "Mobile Apps", "Data Analysis", "Video Editing", "Marketing"]
    statuses = ["Open", "In Progress", "Completed", "Closed"]
    end = datetime(2026, 7, 27)
    start = end - timedelta(days=90)
    dates = [start + timedelta(days=random.randint(0, 90)) for _ in range(n)]
    df = pd.DataFrame({
        "id": range(1001, 1001 + n),
        "platform": np.random.choice(platforms, n, p=[0.35, 0.25, 0.25, 0.15]),
        "category": np.random.choice(categories, n),
        "budget": np.clip(np.random.lognormal(6.5, 1.2, n).astype(int), 50, 50000),
        "date": dates,
        "status": np.random.choice(statuses, n, p=[0.3, 0.25, 0.35, 0.1]),
        "responses": np.random.poisson(8, n)
    })
    df["date"] = pd.to_datetime(df["date"])
    return df


df = load_data()

st.markdown("""
<div class="modern-header">
    <h1>Freelance Analytics</h1>
    <p>Real-time market intelligence across freelance platforms. Filter, visualize, and export your data.</p>
</div>
""", unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="filter-bar">', unsafe_allow_html=True)
    f1, f2, f3, f4, f5 = st.columns([2, 2, 2, 2, 2])
    with f1:
        platforms = st.multiselect("Platform", options=df["platform"].unique(), default=df["platform"].unique())
    with f2:
        categories = st.multiselect("Category", options=df["category"].unique(), default=df["category"].unique())
    with f3:
        status_filter = st.multiselect("Status", options=df["status"].unique(), default=df["status"].unique())
    with f4:
        min_budget, max_budget = st.slider("Budget", int(df["budget"].min()), int(df["budget"].max()),
                                           (int(df["budget"].min()), int(df["budget"].max())))
    with f5:
        date_range = st.date_input("Date Range", (df["date"].min().date(), df["date"].max().date()),
                                   min_value=df["date"].min().date(), max_value=df["date"].max().date())
    st.markdown('</div>', unsafe_allow_html=True)

filtered_df = df[
    df["platform"].isin(platforms) &
    df["category"].isin(categories) &
    (df["budget"] >= min_budget) &
    (df["budget"] <= max_budget) &
    (df["date"] >= pd.Timestamp(date_range[0])) &
    (df["date"] <= pd.Timestamp(date_range[1])) &
    df["status"].isin(status_filter)
]

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f'<div class="glass-card"><div class="kpi-icon purple">📊</div><div class="kpi-value">{len(filtered_df):,}</div><div class="kpi-label">Total Orders</div><div class="kpi-change">↑ 12.5% vs last month</div></div>', unsafe_allow_html=True)
with k2:
    st.markdown(f'<div class="glass-card"><div class="kpi-icon blue">💰</div><div class="kpi-value">${filtered_df["budget"].mean():,.0f}</div><div class="kpi-label">Average Budget</div><div class="kpi-change">↑ 8.3% vs last month</div></div>', unsafe_allow_html=True)
with k3:
    st.markdown(f'<div class="glass-card"><div class="kpi-icon green">📈</div><div class="kpi-value">${filtered_df["budget"].sum():,.0f}</div><div class="kpi-label">Total Market Value</div><div class="kpi-change">↑ 24.1% vs last month</div></div>', unsafe_allow_html=True)
with k4:
    st.markdown(f'<div class="glass-card"><div class="kpi-icon orange">💬</div><div class="kpi-value">{filtered_df["responses"].mean():.1f}</div><div class="kpi-label">Avg Responses</div><div class="kpi-change">↓ 2.1% vs last month</div></div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["Overview", "Analytics", "Data"])

with tab1:
    st.markdown('<div class="section-title">Market Overview</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown('<div class="chart-header"><div class="chart-title">Platform Distribution</div><div class="chart-subtitle">Orders by freelance platform</div></div>', unsafe_allow_html=True)
        pc = filtered_df["platform"].value_counts().reset_index()
        pc.columns = ["Platform", "Count"]
        fig = px.pie(pc, values="Count", names="Platform", hole=0.65,
                     color_discrete_sequence=["#8b5cf6", "#6366f1", "#3b82f6", "#06b6d4"])
        fig.update_traces(
            textposition="outside",
            textinfo="percent+label",
            textfont_color="#94a3b8",
            textfont_size=12,
            pull=[0.02]*len(pc),
            rotation=45,
            marker_line_width=0
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#94a3b8",
            showlegend=False,
            margin=dict(t=10,b=10,l=10,r=10),
            height=340
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown('<div class="chart-header"><div class="chart-title">Revenue by Category</div><div class="chart-subtitle">Total budget per category</div></div>', unsafe_allow_html=True)
        cb = filtered_df.groupby("category")["budget"].sum().reset_index().sort_values("budget", ascending=True)
        fig = px.bar(cb, x="budget", y="category", orientation="h",
                     color="budget",
                     color_continuous_scale=["#1e1b4b", "#312e81", "#4c1d95", "#6d28d9", "#8b5cf6", "#a78bfa"])
        fig.update_traces(marker_line_width=0, opacity=0.85)
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#94a3b8",
            xaxis_title="",
            yaxis_title="",
            coloraxis_showscale=False,
            margin=dict(t=10,b=10,l=10,r=10),
            height=340,
            xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.03)", tickprefix="$", tickformat=",.0f"),
            yaxis=dict(showgrid=False)
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

with tab2:
    st.markdown('<div class="section-title">Trends & Distribution</div>', unsafe_allow_html=True)
    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown('<div class="chart-header"><div class="chart-title">Orders Over Time</div><div class="chart-subtitle">Daily order volume trend</div></div>', unsafe_allow_html=True)
        do = filtered_df.groupby("date").size().reset_index(name="orders")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=do["date"],
            y=do["orders"],
            mode="lines+markers",
            line=dict(color="#8b5cf6", width=2.5, shape="spline"),
            marker=dict(size=5, color="#8b5cf6", line=dict(color="rgba(139,92,246,0.3)", width=3)),
            fill="tozeroy",
            fillcolor="rgba(139,92,246,0.08)",
            hovertemplate="<b>%{x|%b %d, %Y}</b><br>Orders: %{y}<extra></extra>"
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#64748b",
            xaxis_title="",
            yaxis_title="",
            margin=dict(t=10,b=10,l=10,r=10),
            height=360,
            hovermode="x unified",
            xaxis=dict(showgrid=False, tickformat="%b %d"),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.03)")
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

    with c4:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.markdown('<div class="chart-header"><div class="chart-title">Budget Distribution</div><div class="chart-subtitle">Frequency histogram of project budgets</div></div>', unsafe_allow_html=True)
        fig = px.histogram(filtered_df, x="budget", nbins=20,
                           color_discrete_sequence=["#3b82f6"])
        fig.update_traces(
            marker_line_color="rgba(59,130,246,0.5)",
            marker_line_width=1,
            opacity=0.7,
            hovertemplate="<b>$%{x:,.0f}</b><br>Count: %{y}<extra></extra>"
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#64748b",
            xaxis_title="",
            yaxis_title="",
            margin=dict(t=10,b=10,l=10,r=10),
            height=360,
            bargap=0.15,
            xaxis=dict(showgrid=False, tickprefix="$", tickformat=",.0f"),
            yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.03)")
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        st.markdown('</div>', unsafe_allow_html=True)

with tab3:
    st.markdown('<div class="section-title">Order Records</div>', unsafe_allow_html=True)
    if len(filtered_df) > 0:
        dd = filtered_df.copy()
        dd["date"] = dd["date"].dt.strftime("%Y-%m-%d")
        dd = dd.sort_values("date", ascending=False).head(100)

        rows = ""
        for _, row in dd.iterrows():
            status_class = {
                "Completed": "badge-done",
                "Open": "badge-open",
                "In Progress": "badge-progress",
                "Closed": "badge-closed"
            }.get(row['status'], "badge-open")
            rows += f"""
            <tr>
                <td>#{row['id']}</td>
                <td>{row['platform']}</td>
                <td>{row['category']}</td>
                <td>${row['budget']:,}</td>
                <td>{row['date']}</td>
                <td><span class="badge {status_class}">{row['status']}</span></td>
                <td>{row['responses']}</td>
            </tr>
            """

        table_html = f"""
        <div class="chart-box" style="padding:0;overflow:hidden;">
            <div style="padding:16px 20px;border-bottom:1px solid rgba(255,255,255,0.06);display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;">
                <div style="font-size:0.875rem;color:#64748b;">Showing <strong style="color:#f1f5f9">{len(dd)}</strong> of <strong style="color:#f1f5f9">{len(filtered_df)}</strong> records</div>
            </div>
            <div style="overflow-x:auto;">
                <table class="modern-table">
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Platform</th>
                            <th>Category</th>
                            <th>Budget</th>
                            <th>Date</th>
                            <th>Status</th>
                            <th>Responses</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows}
                    </tbody>
                </table>
            </div>
        </div>
        """
        st.markdown(table_html, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        csv = filtered_df.to_csv(index=False).encode("utf-8")
        st.download_button(label="⬇ Download CSV", data=csv, file_name="freelance_orders.csv", mime="text/csv")
    else:
        st.info("No orders match the selected filters.", icon="ℹ️")

st.markdown("<div class='footer-text'>Built with Streamlit + Plotly</div>", unsafe_allow_html=True)
