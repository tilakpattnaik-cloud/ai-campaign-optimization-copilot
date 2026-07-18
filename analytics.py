import pandas as pd


# ==================================================
# Overall KPIs
# ==================================================

def calculate_kpis(df: pd.DataFrame) -> dict:

    total_spend = df["Spend"].sum()
    total_revenue = df["Revenue"].sum()
    total_impressions = df["Impressions"].sum()
    total_clicks = df["Clicks"].sum()
    total_conversions = df["Conversions"].sum()
    total_viewable_impressions = df["Viewable Impressions"].sum()
    total_budget = df["Daily Budget"].sum()

    return {
        "Spend": total_spend,
        "Revenue": total_revenue,
        "Conversions": total_conversions,
        "ROAS": total_revenue / total_spend if total_spend else 0,
        "CTR": (total_clicks / total_impressions) * 100 if total_impressions else 0,
        "CPA": total_spend / total_conversions if total_conversions else 0,
        "Viewability": (total_viewable_impressions / total_impressions) * 100 if total_impressions else 0,
        "Budget Utilization": (total_spend / total_budget) * 100 if total_budget else 0
    }


# ==================================================
# Campaign Status Rules
# ==================================================

def get_campaign_status(roas, budget_utilization, ctr):

    if roas >= 4 and budget_utilization >= 95:
        return "🚀 Scale", "Excellent ROAS with fully utilized budget"

    if roas < 2:
        return "🔴 Pause", "ROAS below acceptable threshold"

    if roas < 3:
        return "🟡 Optimize", "ROAS needs improvement"

    if ctr < 1:
        return "🟡 Optimize", "Low CTR suggests creative or targeting issue"

    return "🟢 Healthy", "Campaign performing within expected thresholds"


# ==================================================
# Campaign Summary
# ==================================================

def get_campaign_summary(df: pd.DataFrame):

    campaign_df = (
        df.groupby("Campaign", as_index=False)
        .agg({
            "Daily Budget": "sum",
            "Spend": "sum",
            "Revenue": "sum",
            "Impressions": "sum",
            "Clicks": "sum",
            "Conversions": "sum"
        })
    )

    campaign_df["CTR"] = (
        campaign_df["Clicks"] /
        campaign_df["Impressions"] * 100
    )

    campaign_df["CPA"] = (
        campaign_df["Spend"] /
        campaign_df["Conversions"]
    )

    campaign_df["ROAS"] = (
        campaign_df["Revenue"] /
        campaign_df["Spend"]
    )

    campaign_df["Budget Utilization"] = (
        campaign_df["Spend"] /
        campaign_df["Daily Budget"] * 100
    )

    status = campaign_df.apply(
        lambda row: get_campaign_status(
            row["ROAS"],
            row["Budget Utilization"],
            row["CTR"]
        ),
        axis=1
    )

    campaign_df["Status"] = status.apply(lambda x: x[0])
    campaign_df["Reason"] = status.apply(lambda x: x[1])

    campaign_df = campaign_df[[
        "Campaign",
        "Status",
        "Reason",
        "Spend",
        "Revenue",
        "ROAS",
        "CPA",
        "CTR",
        "Conversions"
    ]]

    campaign_df = campaign_df.sort_values(
        by="Revenue",
        ascending=False
    ).reset_index(drop=True)

    return campaign_df