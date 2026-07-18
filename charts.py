import plotly.express as px


def revenue_by_campaign(df):

    fig = px.bar(
        df,
        x="Campaign",
        y="Revenue",
        title="Revenue by Campaign"
    )

    fig.update_layout(
        xaxis_title="Campaign",
        yaxis_title="Revenue",
        height=450
    )

    return fig


def spend_by_campaign(df):

    fig = px.bar(
        df,
        x="Campaign",
        y="Spend",
        title="Spend by Campaign"
    )

    fig.update_layout(
        xaxis_title="Campaign",
        yaxis_title="Spend",
        height=450
    )

    return fig


def roas_by_campaign(df):

    fig = px.bar(
        df,
        x="Campaign",
        y="ROAS",
        title="ROAS by Campaign"
    )

    fig.update_layout(
        xaxis_title="Campaign",
        yaxis_title="ROAS",
        height=450
    )

    return fig