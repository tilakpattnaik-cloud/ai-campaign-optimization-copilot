import ollama


MODEL = "gemma4"


def ask_copilot(question, kpis, campaign_summary, recommendations):

    prompt = f"""
You are an experienced Performance Marketing Analyst.

You are helping a Marketing Manager analyze campaign performance.

You have access to:

==============================
OVERALL KPIs
==============================
{kpis}

==============================
CAMPAIGN PERFORMANCE
==============================
{campaign_summary.to_string(index=False)}

==============================
RULE-BASED RECOMMENDATIONS
==============================
{recommendations.to_string(index=False)}

The campaign performance metrics are the PRIMARY source of truth.

The rule-based recommendations are only guidance.

Always reason using the campaign metrics first.

Examples:

- If asked which campaigns deserve more budget, identify campaigns with the highest ROAS, CTR, conversions and strong budget utilization.

- If asked which campaigns should be paused, identify campaigns with poor ROAS and weak CTR.

- If asked which campaigns need optimization, explain whether the issue is CTR, CPA, ROAS or budget utilization.

- If asked to compare campaigns, use the metrics to justify your answer.

Never simply repeat the recommendation table.

Always explain WHY.

Keep answers concise, practical and business-focused.

User Question:
{question}
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]