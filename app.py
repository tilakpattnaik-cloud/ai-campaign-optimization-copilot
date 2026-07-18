import streamlit as st
import pandas as pd

from analytics import calculate_kpis, get_campaign_summary
from charts import (
    revenue_by_campaign,
    spend_by_campaign,
    roas_by_campaign
)
from recommendations import generate_recommendations
from llm import generate_campaign_brief
from copilot import ask_copilot


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="AI Campaign Optimization Copilot",
    page_icon="📈",
    layout="wide"
)

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("📈 AI Campaign Optimization Copilot")

st.markdown(
    "Upload a campaign performance report to analyze campaign health and receive AI-powered optimization recommendations."
)

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.header("Campaign Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload Campaign CSV",
    type=["csv"]
)

# --------------------------------------------------
# Main
# --------------------------------------------------

if uploaded_file is None:

    st.info("👈 Upload a campaign CSV to begin.")

else:

    df = pd.read_csv(uploaded_file)

    kpis = calculate_kpis(df)
    campaign_summary = get_campaign_summary(df)
    recommendations = generate_recommendations(campaign_summary)

    campaign_brief = generate_campaign_brief(
        kpis,
        recommendations
    )

    st.success(f"Loaded {len(df)} rows.")

    # --------------------------------------------------
    # KPI Cards
    # --------------------------------------------------

    st.subheader("Campaign Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Spend",
        f"₹{kpis['Spend']:,.0f}"
    )

    c2.metric(
        "Revenue",
        f"₹{kpis['Revenue']:,.0f}"
    )

    c3.metric(
        "ROAS",
        f"{kpis['ROAS']:.2f}"
    )

    c4.metric(
        "Conversions",
        f"{kpis['Conversions']:,.0f}"
    )

    st.divider()

    # --------------------------------------------------
    # AI Brief
    # --------------------------------------------------

    st.subheader("🤖 AI Campaign Optimization Brief")

    st.info(campaign_brief)

    st.divider()

    # --------------------------------------------------
    # Campaign Status
    # --------------------------------------------------

    st.subheader("Campaign Status")

    status_counts = campaign_summary["Status"].value_counts()

    a, b, c, d = st.columns(4)

    a.metric("🚀 Scale", status_counts.get("🚀 Scale", 0))
    b.metric("🟢 Healthy", status_counts.get("🟢 Healthy", 0))
    c.metric("🟡 Optimize", status_counts.get("🟡 Optimize", 0))
    d.metric("🔴 Pause", status_counts.get("🔴 Pause", 0))

    st.divider()

    # --------------------------------------------------
    # Campaign Table
    # --------------------------------------------------

    st.subheader("Campaign Performance")

    st.dataframe(
        campaign_summary.style.format({
            "Spend": "₹{:,.0f}",
            "Revenue": "₹{:,.0f}",
            "ROAS": "{:.2f}",
            "CPA": "₹{:,.2f}",
            "CTR": "{:.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # --------------------------------------------------
    # Charts
    # --------------------------------------------------

    st.subheader("Campaign Insights")

    left, right = st.columns(2)

    with left:
        st.plotly_chart(
            revenue_by_campaign(campaign_summary),
            use_container_width=True
        )

    with right:
        st.plotly_chart(
            spend_by_campaign(campaign_summary),
            use_container_width=True
        )

    st.plotly_chart(
        roas_by_campaign(campaign_summary),
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # Recommendations
    # --------------------------------------------------

    st.subheader("Optimization Recommendations")

    st.dataframe(
        recommendations,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # --------------------------------------------------
    # AI Copilot
    # --------------------------------------------------

    st.subheader("💬 Ask the AI Copilot")

    question = st.text_input(
        "Ask anything about your campaigns",
        placeholder="Example: Which campaign should I increase budget for?"
    )

    if st.button("Ask AI"):

        if question.strip():

            with st.spinner("Analyzing campaigns..."):

                answer = ask_copilot(
                    question,
                    kpis,
                    campaign_summary,
                    recommendations
                )

            st.success(answer)

    st.divider()

    # --------------------------------------------------
    # Raw Data
    # --------------------------------------------------

    with st.expander("Raw Campaign Data"):

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )