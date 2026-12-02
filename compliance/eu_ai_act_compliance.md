# ClearPath – EU AI Act Compliance

**Regulation:** EU AI Act (Regulation (EU) 2024/1689), as amended by the AI Omnibus (Regulation (EU) 2026/1744, in force since 27 July 2026).
**Status checked:** 2 December 2026.
**Note:** this is a self-assessment for a student project, not legal advice. A legal check is planned before launch (see `roi_risk_assessment.md`).

**Result in one line:** ClearPath is a **limited-risk AI system**. It is **not high-risk** and **not prohibited**. The transparency rules in **Article 50** apply, together with **AI literacy (Article 4)**.

## 1. Risk classification, step by step

| Step | Question | Answer for ClearPath | Result |
|---|---|---|---|
| 1 | **Is it an AI system** (Art. 3(1))? | Yes. It uses gpt-4o-mini to sort questions, write answers, translate, read letters and turn speech into text. | ✅ In scope |
| 2 | **What is our role?** | Chleo's company offers ClearPath under its own name → **provider** (Art. 3(3)). It also runs it for its clients → **deployer** (Art. 3(4)). OpenAI is the provider of the underlying general-purpose AI model. | Provider + deployer |
| 3 | **Is it a prohibited practice** (Art. 5)? | No. No manipulation, no use of people's weaknesses to harm them, no social scoring, no emotion recognition, no biometric identification, no profiling. | ❌ Not prohibited |
| 4 | **Is it part of a regulated product** (Art. 6(1), Annex I)? | No. It is not a safety part of a machine, medical device, toy, car, etc. | ❌ Not high-risk |
| 5 | **Is it in an Annex III high-risk area** (Art. 6(2))? | Checked below. ClearPath only **informs** people. It does not decide about anyone, and it is **not used by authorities**. | ❌ Not high-risk |
| 6 | **Does Article 50 (transparency) apply?** | Yes. ClearPath talks directly with people (50(1)) and creates text and audio (50(2)). | ⚠️ **Limited risk** |
| 7 | **Other duties?** | AI literacy for staff (Art. 4). The general-purpose AI model duties (Art. 53–55) are OpenAI's, not ours. | ✅ Covered |

### Annex III check (why ClearPath is not high-risk)

| Annex III area | Could it apply? | Why not |
|---|---|---|
| 1. Biometrics | No | No biometric data, no face or voice identification (speech is only turned into text) |
| 3. Education | No | ClearPath does not decide on admission or grade anyone |
| 4. Employment | No | Not used for hiring or managing workers |
| 5(a). Public assistance and benefits | No | ClearPath does not decide who gets a benefit. It is not used **by public authorities**. It only explains official steps |
| 5(b). Creditworthiness | No | No credit scoring |
| 5(d). Emergency calls | No | It does not sort or send emergency services. Emergencies get fixed numbers (112, 110) and no AI answer |
| 7. Migration, asylum, border control | No | Only applies to systems used **by or for competent authorities**. ClearPath is used by private people to understand rules |
| 8. Justice and democracy | No | Not used by courts. Gives general information, not legal advice |

**Boundary we keep (out of scope):** if an authority (e.g. an Ausländerbehörde or a Jobcenter) ever wanted to use ClearPath to **assess people or decide on applications**, it could become **high-risk** (Annex III, points 5 or 7). This use is excluded in `use_case_definition.md`.

## 2. Mandatory requirements (limited risk)

| Requirement | What the law asks | How ClearPath meets it | Status |
|---|---|---|---|
| **Art. 50(1) – Tell people they talk to AI** | People must be informed that they are interacting with an AI system, at the latest at the first interaction | Under the header: *"Answers are created by AI. Please check important details."* Sidebar explains "How ClearPath works" in 4 steps | ✅ Done |
| **Art. 50(2) – Mark AI-generated content** | Synthetic text and audio must be marked in a machine-readable way, so it can be detected as AI-generated | **Visible:** every answer is shown under the AI notice and ends with "ClearPath gives general information, not legal advice." **Machine-readable:** planned for the pilot (metadata on answers and audio, following the Commission's guidelines and code of practice) | 🟠 Partly – open item |
| **Art. 4 – AI literacy** | Staff who run or use the AI must understand it well enough | Short training for consultants and the fact-checker: what ClearPath can and cannot do, how to read LangSmith, how to report errors | 🟠 Planned for the pilot |
| **Art. 50(3) – Emotion recognition / biometrics** | Inform people if used | Not used | ➖ Not relevant |
| **Art. 50(4) – Deepfakes / public-interest text** | Label deepfakes and AI text published on public-interest topics | ClearPath makes no deepfakes and does not publish texts to the public; it answers one person's question | ➖ Not relevant |

**Voluntary good practice** (not required for limited risk, but we do it because Chleo fears a "black box"):
- **Human oversight:** complex cases go to a human, emergencies never get an AI answer
- **Accuracy:** answers only from official facts with sources, deadlines copied exactly, monthly fact check
- **Logging:** every AI step is traced in LangSmith (during development and the pilot)
- **Robustness:** error handling, safe default category, backup voice, model as a setting

## 3. Conformity Assessment Summary

**System:** ClearPath MVP (Streamlit + LangGraph, gpt-4o-mini)
**Provider:** Chleo's company (Berlin, ~80 employees)
**Intended purpose:** give people in Germany general, step-by-step information about everyday problems, in 12 languages, by text or voice, based on official sources. Also: explain official letters, show nearby places (no AI) and a first-arrival checklist (no AI).
**Users:** anyone in Germany, German or not. No account needed.
**Not intended for:** legal advice, medical diagnosis, decisions about people, use by authorities, users outside Germany.

**Classification:** limited risk (Article 50). **No formal conformity assessment** (CE marking, notified body, EU database registration) is required, because those apply only to high-risk systems. This summary documents our self-assessment.

**Evidence we have:**

| Area | Evidence |
|---|---|
| Transparency | AI notice in the app (`mvp/app.py`), sidebar "How ClearPath works", disclaimer on every answer |
| Accuracy | Official facts with sources (`mvp/graph.py`), deadline rule, tests in `mvp/mvp_documentation.md` |
| Safety | Emergency path without AI, emergency numbers always visible, emergency tests |
| Monitoring | LangSmith traces, incl. a real error found and fixed (`langsmith/monitoring_notes.md`) |
| Robustness | Error handling and fallbacks (`mvp/mvp_documentation.md`, section 4) |
| Data protection | `compliance/gdpr_documentation.md` |
| Risks | Risk matrix with 10 risks (`roi_risk_assessment.md`) |

**Open items before launch:**

| # | Item | Owner | When |
|---|---|---|---|
| 1 | Machine-readable marking of AI text and audio (Art. 50(2)) | Developer | Before pilot |
| 2 | AI literacy training for staff (Art. 4) | Chleo / team lead | Before pilot |
| 3 | Legal check: AI Act classification and Rechtsdienstleistungsgesetz | External lawyer | Before pilot |
| 4 | Fact-check step and bigger test set (emergency 100%, deadlines 100%) | Developer | Before full launch |

**Re-check the classification when:** a new feature is added, the purpose changes, an authority wants to use ClearPath, or the EU publishes new guidelines. At least **once a year**.

**Decision:** ClearPath may go into the pilot once open items 1–3 are done.

## 4. Technical Documentation Outline

Not legally required for limited risk, but this structure keeps the system explainable and ready if the rules or the use ever change.

1. **General description**
   1.1 Intended purpose and users · 1.2 What ClearPath does not do · 1.3 Version and release history
2. **System design**
   2.1 Architecture (Streamlit app + LangGraph: sort → answer → translate) · 2.2 Features and which ones use AI · 2.3 Models and providers (gpt-4o-mini, speech models, backup voice, OpenStreetMap)
3. **Data**
   3.1 Official facts and their sources · 3.2 How facts are updated (monthly) · 3.3 Test data (synthetic only) · 3.4 What user data is processed (see GDPR documentation)
4. **Prompts and rules**
   4.1 Sorting prompt and categories · 4.2 Answer rules (official facts only, exact deadlines, no legal advice) · 4.3 Translation rules
5. **Human oversight**
   5.1 Emergency path · 5.2 Handover to consultants · 5.3 Who can stop or change the system
6. **Accuracy, robustness and testing**
   6.1 Test set and results · 6.2 Error handling and fallbacks · 6.3 Known limits
7. **Monitoring**
   7.1 LangSmith traces · 7.2 Error alerts · 7.3 How problems are reported and fixed
8. **Transparency**
   8.1 AI notice to users · 8.2 Marking of AI-generated content · 8.3 User information and disclaimers
9. **Risk management**
   9.1 Risk matrix · 9.2 Mitigations · 9.3 Review schedule
10. **Change log and responsibilities**
   10.1 Who owns what · 10.2 Model changes (e.g. model retirement) · 10.3 Classification re-checks

## Sources

- EU AI Act, Regulation (EU) 2024/1689: Articles 3, 4, 5, 6, 50, 53–55, Annexes I and III
- AI Omnibus, Regulation (EU) 2026/1744 (in force since 27 July 2026): postpones the high-risk rules; Article 50 applies since 2 August 2026
- European Commission guidelines on the Article 50 transparency obligations (2026)
