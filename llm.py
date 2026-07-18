import ollama


MODEL = "gemma4"


def generate_campaign_brief(kpis, recommendations):

    prompt = f"""
You are a senior digital advertising strategist.

Write a concise executive campaign optimization summary.

Overall KPIs:

{kpis}

Recommendations:

{recommendations.to_string(index=False)}

Requirements:

- Maximum 200 words
- Professional tone
- Start with an executive summary
- Mention the strongest campaigns
- Mention weak campaigns
- Mention the highest-priority actions
- Use bullet points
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