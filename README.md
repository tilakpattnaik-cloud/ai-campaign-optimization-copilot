# AI Campaign Optimization Copilot

An AI-powered campaign analytics application that combines deterministic marketing analytics with Generative AI to help marketers analyze campaign performance, generate optimization recommendations and interact with campaign data using natural language.

Instead of relying on an LLM to analyze raw CSV data directly, this project separates business logic from AI reasoning. Python performs all calculations while the LLM focuses on summarization and conversational insights.

---

## Demo

<img width="1816" height="957" alt="streamlit" src="https://github.com/user-attachments/assets/ae1b81ef-1ad4-46fb-9566-e936a6db9c71" />

- Dashboard Overview
- Campaign Performance Charts
- AI Executive Summary
- AI Copilot

---

## Features

### Campaign Analytics
- Upload campaign performance CSV
- Calculate key marketing KPIs
- Campaign-level performance summary
- Campaign health classification

### Interactive Dashboard
- Revenue by Campaign
- Spend by Campaign
- ROAS by Campaign
- KPI Cards

### Rule-Based Optimization
Automatically identifies campaigns to:

- 🚀 Scale
- 🟢 Healthy
- 🟡 Optimize
- 🔴 Pause

based on business rules using ROAS, CTR and Budget Utilization.

### AI Executive Summary
Uses a local Gemma model (via Ollama) to generate a concise business summary of campaign performance.

Example:

> Revenue is primarily driven by Credit Card and Travel Fest campaigns while Fashion Week requires optimization due to weaker ROAS and CTR.

### AI Campaign Copilot

Ask questions like:

- Which campaign should receive more budget?
- Compare Credit Card and Travel Fest.
- Which campaign should I pause?
- What's my biggest optimization opportunity?
- Give me an executive summary.

---

# Architecture

```
                    Campaign CSV
                         │
                         ▼
                  pandas DataFrame
                         │
      ┌──────────────────┼──────────────────┐
      │                  │                  │
      ▼                  ▼                  ▼
analytics.py        charts.py      recommendations.py
      │                  │                  │
      │                  │                  │
 KPI Engine        Visualization      Rule Engine
      │                  │                  │
      └──────────────┬───┴──────────────────┘
                     │
                     ▼
                app.py (Orchestrator)
                     │
      ┌──────────────┴───────────────┐
      ▼                              ▼
  llm.py                        copilot.py
Executive Summary          Conversational AI
      │                              │
      └──────────────┬───────────────┘
                     ▼
               Gemma (Ollama)
```

---

# Project Structure

```
ai-campaign-optimization-copilot/

│
├── app.py
├── analytics.py
├── charts.py
├── recommendations.py
├── llm.py
├── copilot.py
├── config.py
├── prompts.py
├── utils.py
├── requirements.txt
├── README.md
│
├── data/
│   └── sample_campaign_data.csv
│
└── assets/
```

---

# Module Responsibilities

## analytics.py

Responsible for deterministic business logic.

Calculates:

- Revenue
- Spend
- ROAS
- CTR
- CPA
- Viewability
- Budget Utilization
- Campaign Health

---

## charts.py

Creates Plotly visualizations for:

- Revenue
- Spend
- ROAS

---

## recommendations.py

Implements deterministic optimization rules.

Example:

- High ROAS + High Budget Utilization → Scale
- Low ROAS → Pause
- Low CTR → Optimize

---

## llm.py

Generates executive summaries from structured campaign metrics.

The LLM explains campaign performance but never calculates metrics.

---

## copilot.py

Provides conversational analytics over campaign performance.

Instead of querying raw CSV data, the copilot reasons over:

- KPIs
- Campaign Summary
- Optimization Recommendations

to answer business questions.

---

# Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- Ollama
- Gemma
- Git
- VS Code

---

# Why this Architecture?

A common GenAI demo sends raw CSV data directly to an LLM.

```
CSV
 ↓
LLM
 ↓
Answer
```

This project instead follows a production-oriented architecture.

```
CSV
 ↓
Python Analytics
 ↓
Structured Metrics
 ↓
Rule Engine
 ↓
LLM
 ↓
Business Insights
```

Benefits:

- Deterministic calculations
- Explainable business logic
- Lower hallucination risk
- Better separation of concerns
- Easier testing and maintenance

---

# How to Run

### 1. Clone repository

```bash
git clone <repo-url>
cd ai-campaign-optimization-copilot
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start Ollama

```bash
ollama run gemma3
```

### 4. Launch Streamlit

```bash
streamlit run app.py
```

---

# Sample Questions

- Which campaign should receive more budget?
- Which campaign should I pause?
- Compare Credit Card and Travel Fest.
- Which campaign has the highest ROAS?
- What's the biggest optimization opportunity?
- Summarize today's campaign performance.
- Give me today's optimization plan.

---

# Future Improvements

- Connect to Google Ads / DV360 APIs
- Intent detection before LLM reasoning
- Multi-file campaign ingestion
- Historical trend analysis
- Budget simulation
- Multi-account support
- Agentic campaign optimization workflows

---

# Learning Outcomes

This project helped me understand:

- Building AI-native product workflows
- Modular application architecture
- Streamlit application development
- Orchestrating multiple AI and non-AI modules
- Deterministic analytics vs LLM reasoning
- Designing conversational analytics experiences
