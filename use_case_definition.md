# ClearPath – Use Case Definition

## 1. Business problem

Everyday problems in Germany (registering a flat, a lost passport, an official letter, a job loss) are hard to solve. Rules are complex, offices are hard to reach, and most information is only in German.

Official data confirms this. In the Destatis Life Events Survey 2023, people rated their experience with authorities at only **1.0 on a scale from –2 to +2**. The **understandability of the law (0.5)** and **finding information online (0.6)** were among the worst-rated parts. Germany has about **14 million foreign residents** (Destatis 2025), but the problem affects Germans too.

For Chleo's company, this means: consultants spend many hours answering the **same routine questions** again and again, and people often need help **outside office hours**.

## 2. Company profile

| | |
|---|---|
| **Client** | Chleo, CEO |
| **Industry** | Public & Citizen Services (GovTech): everyday-life advice and support |
| **Size** | Medium, about 80 employees, Berlin |
| **Today** | Consultants answer questions by phone, email and in person, during office hours, mostly in German and English |
| **Attitude to AI** | Interested, but afraid AI is a "black box" that gives wrong answers |

**Synthetic example data** (1,000 enquiries, created for this project, clearly labelled, see `data/synthetic_enquiries_2026.csv`):
- **64%** are routine questions that have clear official steps
- **26%** need a human expert
- **48%** arrive outside office hours
- Of 359 consultant hours, **163 hours** go into routine questions

*These numbers are an assumption based on synthetic data. The pilot will measure the real share for Chleo's company (Round 1 feedback).*

## 3. Proposed AI solution

**ClearPath** is an AI guide that answers everyday problems in Germany, by voice or text, in 12 languages, with clear step-by-step guidance from official sources.

**System type:** an AI assistant built as a **fixed LangGraph workflow** (not an autonomous agent). Each question always goes through the same, visible steps:

1. **Sort** the question: routine / urgent / complex / emergency
2. **Answer** only from official facts, with source links (emergencies: fixed numbers, no AI)
3. **Translate** into the user's language

**Extra features:** voice input and output, an official letter scanner, "Near me" (doctors, pharmacies, schools, Kitas… from OpenStreetMap) and a first-arrival checklist. "Near me" and the checklist use **no AI**, so nothing can be invented there.

**What ClearPath does for Chleo:** it answers the routine questions 24/7, so consultants have more time for the hard cases (court, divorce, disputes). Complex cases are handed over to a human.

## 4. Stakeholders

| Stakeholder | Interest | What ClearPath gives them |
|---|---|---|
| **Chleo (CEO)** | Save consultant time, grow, no risk to the company's reputation | Routine questions handled by AI, every answer traceable in LangSmith |
| **Consultants** | Less repetitive work, more time for real cases | Only complex cases reach them |
| **Users (residents in Germany)** | Fast, correct help in their own language, also at night | Answers in seconds, 12 languages, voice, official sources |
| **Authorities / official sources** | Correct information, fewer wrong visits | Answers link to the official source |
| **Data protection officer** | GDPR compliance | No accounts, nothing stored, data minimisation |
| **IT / operations** | Stable, affordable system | Error handling, model as a setting, low AI cost |

## 5. Success criteria (measured in the pilot)

| # | Criterion | Target |
|---|---|---|
| 1 | Routine questions answered **without a consultant** | ≥ 60% |
| 2 | **Emergency questions** sent to the emergency path (test set) | 100% |
| 3 | **Deadlines** in answers exactly as in the official source (test set) | 100% |
| 4 | **Response time** per question | < 10 seconds |
| 5 | Users who find the answer **helpful** (short pilot survey) | ≥ 80% |
| 6 | **Consultant hours** spent on routine questions | –50% compared to before the pilot |

## 6. Out of scope

ClearPath does **not**:
- give **legal advice** (Rechtsdienstleistungsgesetz) or **medical diagnoses**
- **decide** anything about a person, or get used by authorities to make decisions
- fill in forms, book appointments or contact offices **on behalf of** the user
- create **accounts** or **store** questions, voice recordings, letters or locations
- cover countries **outside Germany**

## 7. How the use case evolved since Round 1

- **Same use case, same industry:** decision **KEEP** after the Round 1 feedback.
- **"Urgent" category added:** urgent is not the same as emergency (e.g. lost passport before a flight).
- **12 languages instead of 10:** Ukrainian and Romanian added, based on our own data (2nd and 4th largest foreign groups).
- **Deadline rule:** deadlines must be copied exactly (the job-loss mistake in Round 1).
- **From POC to MVP:** the n8n POC became a working LangGraph + Streamlit app with voice, letter scanner, "Near me" and a first-arrival checklist.
- **Business model idea (from feedback):** free answers for routine questions, paid consultant help for complex cases, which brings new clients to Chleo (see `strategic_plan.md`).