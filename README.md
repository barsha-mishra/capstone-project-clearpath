# ClearPath – Clear steps for everyday life in Germany

**ClearPath is an AI app that answers everyday problems in Germany, by voice or text in 10 languages, with clear step-by-step guidance from official sources.**

Capstone project – Ironhack AI Consulting & Integration Bootcamp
Sector: Public & Citizen Services (GovTech) · Client: Chleo, CEO of an everyday-support company in Berlin (~80 employees)

## 🎥 MVP Demo Video

▶ [Watch the ClearPath demo on Loom](https://www.loom.com/share/d18fc688f7ad4b2399d30a3437ba3852)

📊 [Presentation (PDF)](presentation.pdf)

## The problem

Everyday problems in Germany (registering a flat, a lost passport, an official letter, a job loss) are hard to solve: rules are complex, offices are hard to reach, and information is mostly in German. Official data shows that people are least happy with how understandable the law is and how easy it is to find information. Chleo's consultants spend many hours answering the same routine questions again and again.

## The solution

ClearPath answers in seconds, 24/7:
- in **10 languages** (English, Hindi, German, French, Spanish, Arabic, Turkish, Polish, Chinese, Japanese), by **text or voice**
- with **numbered steps, deadlines and official source links**
- **emergencies** → never answered by AI, only 112 / 110 and help lines
- **complex cases** → general guidance + a human consultant is informed

ClearPath gives general information, not legal advice. It does not store names, accounts or conversations.

## Round 1 deliverables

| Deliverable | Where |
|---|---|
| Sector research, opportunities & risks, use cases | [`research/`](research/) |
| Datasets (public Destatis data + clearly labelled synthetic data) | [`data/`](data/) |
| Tableau dashboard (7 metrics) | [`dashboard/`](dashboard/) · [Tableau Public link](https://public.tableau.com/app/profile/barsha.mishra1113/viz/ClearPathDashboard/ClearPathProblemOverview) |
| n8n proof of concept + tests | [`n8n/`](n8n/) |
| LangSmith monitoring sample | [`langsmith/`](langsmith/) |
| Cost estimate + timeline | [`cost_estimation/`](cost_estimation/) |
| Round 1 decision | [`feedback/round1_decision.md`](feedback/round1_decision.md) |

## Key results so far

- **Proof of concept works:** all 4 paths tested (routine answer in Hindi, complex with consultant email, emergency, empty question).
- **Fast and cheap:** about **2 seconds** and about **$0.0001** per question (measured in LangSmith).
- **Monitoring finds mistakes:** LangSmith caught a wrong category ("lost passport" sorted as an emergency), which was then fixed.
- **AI is not the expensive part:** less than 2% of the running costs. Most of the money goes into keeping the facts correct.

## Tech stack

| Part | Tool |
|---|---|
| Proof of concept (Round 1) | n8n |
| MVP (Round 2) | Python, Streamlit, LangGraph |
| AI models | OpenAI gpt-4o-mini (text), speech-to-text, text-to-speech |
| Knowledge base | RAG with official German sources |
| Monitoring | LangSmith |
| Dashboard | Tableau Public |

The model name is a setting (`MODEL_NAME` in `.env`), so a retired model can be replaced quickly.

## How to run the LangSmith sample

1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your own keys.
3. `python langsmith/clearpath_tracing.py`

## Privacy & data

- Only **public data** (Destatis) and **synthetic data** (clearly labelled) are used. No real company or personal data.
- API keys are never in this repository (`.env` is in `.gitignore`).
- EU AI Act: ClearPath only informs and never decides about people (limited risk, with clear AI transparency).