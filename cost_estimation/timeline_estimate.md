# ClearPath – Timeline Estimate

Based on the 26 work days in `cost_analysis.md`, with one freelance developer and a 15% buffer.

## 1. Build phase (about 6 weeks)

| Week | What is built | Result at the end |
|---|---|---|
| 1 | Collect official sources, build the knowledge base (RAG) | ClearPath can search official sources |
| 2 | LangGraph flow: sort → search → answer → fact-check → translate | Correct answers with sources, in 10 languages |
| 3 | Streamlit app with text and voice | First version people can click and talk to |
| 4 | Post scanner + "Near me" map + first-arrival guide | All main features work |
| 5 | Testing in 10 languages, LangSmith test set, GDPR + EU AI Act documents, legal check | Safe and compliant |
| 6 | Buffer, EU hosting, launch | Ready for the pilot |

## 2. Pilot (8 weeks)

- About 5,000 questions per month from Chleo's clients.
- Every week: check LangSmith (wrong categories, errors, cost, speed) and update the facts.
- Measure: how many questions are answered without a consultant, user feedback, response time.

## 3. Decision point (after the pilot, about week 14)

| Result | Decision |
|---|---|
| Most routine questions answered correctly, users happy | **Go** → open ClearPath to everyone in Germany |
| Some problems | **Improve** → fix and run the pilot 4 more weeks |
| Many wrong answers or low trust | **Stop** → only small costs lost (no big long-term contract) |

## 4. Risks for the timeline

- **Model retirement:** OpenAI sometimes retires models (for example, some speech-to-text models are planned to be removed in Feb 2027). ClearPath keeps the model name as one setting (`MODEL_NAME`), so a switch takes hours, not weeks.
- **Official rules change:** covered by the monthly fact check (2 days per month).
- **Legal check takes longer:** started in week 1, so it runs in parallel.