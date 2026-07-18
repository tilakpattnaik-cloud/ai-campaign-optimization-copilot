import pandas as pd


def generate_recommendations(campaign_df: pd.DataFrame):

    recommendations = []

    for _, row in campaign_df.iterrows():

        status = row["Status"]

        if status == "🚀 Scale":

            recommendation = "Increase daily budget by 20%"
            priority = "High"

        elif status == "🔴 Pause":

            recommendation = "Pause campaign and investigate targeting or bidding"
            priority = "High"

        elif status == "🟡 Optimize":

            if row["CTR"] < 1:
                recommendation = "Refresh creatives or improve audience targeting"
            else:
                recommendation = "Review bidding strategy and landing page"

            priority = "Medium"

        else:

            recommendation = "No action required"
            priority = "Low"

        recommendations.append({
            "Campaign": row["Campaign"],
            "Priority": priority,
            "Recommendation": recommendation
        })

    return pd.DataFrame(recommendations)