# ClearPath – Cost Estimate

All prices checked on 30 Nov 2026. Simple rule used: 1 US$ ≈ 1 € (AI costs are so small that the exchange rate does not change the result).

## 1. Assumptions

| # | Assumption | Value | Source / reason |
|---|---|---|---|
| A1 | Questions per month – pilot | 5,000 | Small start with Chleo's clients |
| A2 | Questions per month – after 1 year | 50,000 | Public app, all of Germany |
| A3 | AI cost per text question (sort + answer + translate) | ~$0.00015 | Measured in LangSmith ($0.0000993 for 2 steps) + translation step |
| A4 | Share of questions asked by voice | 25% | Estimate |
| A5 | Speech-to-text (gpt-4o-mini-transcribe) | $0.003 per minute | OpenAI pricing |
| A6 | Text-to-speech (gpt-4o-mini-tts) | ~$0.015 per minute | OpenAI pricing |
| A7 | Freelance AI developer day rate | €800 (8 h × ~€100) | freelancermap study 2025: average €102/hour in DACH |
| A8 | n8n Cloud Pro | €50/month (annual) | n8n pricing |
| A9 | LangSmith Plus | $39 per seat/month, 10k traces included | LangChain pricing |
| A10 | Hosting | Free for the demo (Streamlit Community Cloud), ~€50/month for an EU server in production | Streamlit hosts only in the US, so production needs EU hosting (GDPR) |
| A11 | Fact checking by a consultant | 2 days per month | Official rules change; someone must update the sources |
| A12 | Length of a voice question / spoken answer | 0.5 min in / 1 min out | Estimate |

## 2. One-time costs – building the product

| Work package | Days | Cost (€800/day) |
|---|---|---|
| Collect official sources for the knowledge base (RAG) | 4 | €3,200 |
| LangGraph flow: sort → search sources → answer → fact-check → translate | 5 | €4,000 |
| Streamlit app with text and voice | 4 | €3,200 |
| Post scanner (letter photo → what it is, deadline, next steps) | 3 | €2,400 |
| "Near me" map (OpenStreetMap) + first-arrival guide | 3 | €2,400 |
| Testing in 10 languages + LangSmith test set | 3 | €2,400 |
| GDPR and EU AI Act documents (privacy notice, risk check) | 2 | €1,600 |
| EU hosting, monitoring and launch | 2 | €1,600 |
| **Subtotal** | **26** | **€20,800** |
| Buffer for surprises (15%) | | €3,120 |
| Legal check by a lawyer (Rechtsdienstleistungsgesetz, GDPR) | | €1,500 |
| **Total one-time** | | **~€25,400** |

## 3. Monthly running costs

| Cost item | Pilot (5,000 questions) | After 1 year (50,000 questions) | How it is calculated |
|---|---|---|---|
| AI for text answers | €0.75 | €7.50 | questions × $0.00015 (A3) |
| Speech-to-text | €1.90 | €19 | 25% voice × 0.5 min × $0.003 |
| Text-to-speech | €19 | €188 | 25% voice × 1 min × $0.015 |
| n8n Cloud (consultant emails, alerts) | €50 | €120 | Pro plan; 50k executions need the bigger Pro tier |
| LangSmith monitoring | €39 | €139 | 1 seat + extra traces above 10k ($2.50 per 1,000) |
| EU hosting | €50 | €100 | bigger server for more users |
| Fact checking by a consultant | €1,600 | €1,600 | 2 days × €800 (A11) |
| **Total per month** | **~€1,760** | **~€2,170** | |
| **Cost per question** | **~€0.35** | **~€0.04** | total ÷ questions |

## 4. Summary – where the money really goes

- **The AI is very cheap.** In the pilot, all AI costs together (text + voice) are only about **€22 per month**, less than 2% of the total.
- **The bigger cost is people, not AI.** About **€1,600 of the €1,760 per month** is a consultant who checks and updates the official facts. This is what keeps ClearPath correct and trustworthy.
- **So the total looks big, but it is mainly the price of correct information**, and the same check work serves 5,000 or 50,000 questions.
- **It gets cheaper with more users:** from about **€0.35 per question** in the pilot to about **€0.04** after one year.
- **One-time build cost:** about **€25,400**.

## 5. Sources

- OpenAI API pricing (gpt-4o-mini, transcribe, TTS): https://developers.openai.com/api/docs/pricing
- n8n pricing: https://n8n.io/pricing
- LangSmith pricing: https://www.langchain.com/pricing-langsmith
- Streamlit Community Cloud limits (hosted in the US): https://docs.streamlit.io/deploy/streamlit-community-cloud/status
- freelancermap IT freelancer study 2025 (average €102/hour): https://www.freelancermap.com/blog/?p=5451
- Own measurement: LangSmith trace, see `../langsmith/monitoring_notes.md`