# ClearPath – GDPR Documentation

**Controller:** Chleo's company (Berlin, ~80 employees), as provider of ClearPath.
**Scope:** the ClearPath MVP (`mvp/`) and the n8n POC (`n8n/`, `poc/`).
**Status checked:** 2 December 2026. Self-assessment for a student project, not legal advice. Contract details with providers (marked *to confirm*) must be checked before the pilot.

**Main principle: privacy by design.** No account, no login, no database. ClearPath does not store questions, voice recordings, letters, checklist answers or ticks. Data only lives in memory while the answer is being created.

## 1. Data flow map

```
                         ┌──────────────────────────── ClearPath app (Streamlit) ────────────────────────────┐
 User (browser) ───────► │  nothing is stored: data only in memory during the request                        │
                         └───────────────────────────────────────────────────────────────────────────────────┘
   │
   ├─ 💬 Question (text) + language ───────────────► OpenAI API (sort → answer → translate) ──► answer to user
   ├─ 🎤 Voice recording ──────────────────────────► OpenAI API (speech-to-text) ──► text ──► same as above
   ├─ 🔊 Answer text (if "read aloud") ────────────► OpenAI API (text-to-speech)
   │                                                  └─ backup in the demo: Google gTTS (answer text only)
   ├─ 📬 Letter photo + language ──────────────────► OpenAI API (vision) ──► explanation to user
   ├─ 📍 Postcode or city ─────────────────────────► OpenStreetMap (Nominatim) ──► list of places
   ├─ ✈️ Purpose, citizenship, family, permit, years ► stays in the app (rules in arrival.py, no AI, not sent anywhere)
   │    └─ City only ──────────────────────────────► OpenStreetMap (nearest Bürgeramt / Ausländerbehörde)
   │
   └─ Monitoring (development and pilot only): every AI step ──► LangSmith (EU region)

 n8n POC only: question + language ──► OpenAI · complex cases ──► email to a consultant · n8n keeps run logs
```

**Data categories ClearPath may receive** (because users type, say or photograph them):

| Category | Example | Why it matters |
|---|---|---|
| Normal personal data | Name, address, postcode, language | Can identify a person |
| **Special categories (Art. 9)** | "I am pregnant and lost my job", a doctor's letter | Health data needs extra protection |
| **Criminal matters (Art. 10)** | A fine or a police letter | Extra protection |
| **Sensitive but not Art. 9** | Citizenship, visa or residence status, family situation | Can lead to discrimination if leaked |
| **Identity numbers** | Tax ID, passport number on a letter | Risk of fraud if leaked |
| **Data about children** | Family questions, children in "Just arrived" | Children need special protection |

## 2. Processing activities register (Art. 30)

| # | Processing | Purpose | Data | Legal basis | Retention | Recipients |
|---|---|---|---|---|---|---|
| P1 | **Answer a question** (text or voice) | Give general guidance with official sources | Question, voice, language, category | Art. 6(1)(b): the service the user asks for · Art. 9(2)(a): explicit consent if the user shares health data | **ClearPath: not stored.** OpenAI: see section 5 | OpenAI (processor) |
| P2 | **Read the answer aloud** | Accessibility, voice output | Answer text | Art. 6(1)(b) | Not stored | OpenAI; in the demo also Google (gTTS) |
| P3 | **Explain a letter** | Explain what the letter means and what to do | Letter photo (may hold names, addresses, ID numbers) | Art. 6(1)(b) · Art. 9(2)(a) if health data | **ClearPath: not stored.** OpenAI: see section 5 | OpenAI (processor) |
| P4 | **Near me** | Show nearby places | Postcode or city, IP address (technical) | Art. 6(1)(b) | Not stored by ClearPath | OpenStreetMap Foundation |
| P5 | **Just arrived checklist** | Build a personal checklist | Purpose, citizenship, family, permit type, years in Germany, city | Art. 6(1)(b) | **Not stored**, not sent to AI. Only the city goes to OpenStreetMap | OpenStreetMap (city only) |
| P6 | **Monitoring** (LangSmith) | Find errors, check quality and cost | Questions, answers, timings, costs | Art. 6(1)(f): legitimate interest in a safe, correct service | Development and pilot only; shortest retention setting; off or anonymised in production | LangChain (processor), EU region |
| P7 | **Consultant hand-over** (n8n POC) | Let a human help with complex cases | Question, language, topic | Art. 6(1)(b) | Delete when the case is closed, at the latest after 6 months | Consultant mailbox (email provider) |
| P8 | **Technical logs** (hosting, n8n runs) | Keep the service running, find errors | IP address, time, error messages | Art. 6(1)(f) | Max. 7 days; n8n run logs turned off or auto-deleted in production | Hosting provider |

**No automated decisions (Art. 22):** ClearPath only informs. It never decides about a person.

## 3. Short DPIA (Art. 35) for the highest-risk processing

**Which processing:** P1 + P3, users send questions and letter photos to an AI provider. This is the highest risk because it can include **health data, residence status, ID numbers and children's data**, often from **vulnerable people** (newcomers who don't speak German), and the provider is outside the EU.

**Why a DPIA:** possibly large scale, special categories (Art. 9), vulnerable people, and new technology (AI).

**Necessity and proportionality**
- Only the question or photo the user chooses to send is processed. No account, no profile, no tracking.
- Users are asked to **cover names, addresses and ID numbers** before uploading a letter (data minimisation).
- "Just arrived" asks about citizenship and family but **does not send these answers to any AI or third party**.
- Without the AI step, the service could not work. There is no less invasive way to explain a letter in 12 languages.

| Risk for people | Likelihood | Impact | Measures | Remaining risk |
|---|---|---|---|---|
| Sensitive data (health, residence status) seen by unauthorised people | Medium | High | Nothing stored in ClearPath · TLS encryption · DPA with OpenAI · no training on API data · shortest retention (ideally zero data retention) | 🟢 Low |
| Transfer to the USA (OpenAI) | High | Medium | EU–US Data Privacy Framework or Standard Contractual Clauses · EU data residency if the provider offers it (*to confirm*) | 🟠 Medium |
| ID numbers on letter photos | Medium | High | Tip to cover them before upload · nothing stored · later: automatic blurring | 🟠 Medium |
| Wrong answer harms the person (e.g. a missed deadline) | Medium | High | Official facts only · deadlines copied exactly · sources on every answer · "check important details" (see `roi_risk_assessment.md`, R1) | 🟠 Medium |
| Monitoring keeps personal data too long | Medium | Medium | LangSmith only in development and pilot · EU region · shortest retention · anonymise or turn off in production | 🟢 Low |
| Demo backup voice sends text to Google without a contract | High (demo) | Medium | **Demo only.** In production: one approved voice provider with a DPA | 🟢 Low (production) |
| Children use ClearPath | Low | Medium | Note: "for people 16 and older, younger users with a parent" (Art. 8 GDPR: in Germany 16) | 🟢 Low |

**Result:** the remaining risk is **acceptable** once the measures marked for the pilot are in place. No prior consultation with the data protection authority (Art. 36) is needed. The DPIA is reviewed before the pilot, before full launch, and when a new feature is added.

## 4. Data subject rights

ClearPath stores almost nothing, so most rights are fulfilled by design. Contact: **privacy@[company].de** (placeholder). Answer within **one month** (Art. 12(3)).

| Right | How ClearPath supports it |
|---|---|
| **Information (Art. 13)** | Privacy notice in the app: what is sent where, why, and for how long. The app already shows: "Answers are created by AI", "No stored questions, voice or letters", "Only the city is sent to OpenStreetMap" |
| **Access (Art. 15)** | ClearPath has no user data to show. For consultant emails (P7) and monitoring traces (P6), we search by date and content the user gives us |
| **Rectification (Art. 16)** | Nothing stored to correct. Users can ask again with corrected details |
| **Erasure (Art. 17)** | Nothing stored in ClearPath. Consultant emails and traces deleted on request. Deletion request passed on to processors where possible |
| **Restriction / objection (Art. 18, 21)** | Users can simply stop using a feature. Objection to monitoring (P6) → trace deleted |
| **Data portability (Art. 20)** | Not relevant: no stored account data |
| **Withdraw consent (Art. 7(3))** | For health data shared in a question: no storage, so withdrawing means not sending it again |
| **No automated decisions (Art. 22)** | ClearPath only gives general information, never decisions |
| **Complaint (Art. 77)** | Users can complain to the data protection authority (in Berlin: Berliner Beauftragte für Datenschutz und Informationsfreiheit) |

## 5. Third parties and cross-border transfers

| Provider | What it gets | Role | Where | Transfer safeguard | Status |
|---|---|---|---|---|---|
| **OpenAI** (AI models) | Questions, voice, letter photos, answers | Processor | USA | DPA · EU–US Data Privacy Framework or Standard Contractual Clauses (*to confirm*) · API data not used for training by default · short retention, ideally zero data retention (*to confirm*) | Needed for pilot |
| **LangChain / LangSmith** (monitoring) | Questions, answers, timings | Processor | EU region (our account uses the EU server) | DPA · SCCs if staff outside the EU can access (*to confirm*) | Development and pilot only |
| **Google (gTTS)** (backup voice) | Answer text only | No contract | USA | **None → demo only** | Replace before pilot |
| **OpenStreetMap Foundation** (Nominatim) | Postcode or city, IP address | Independent service | United Kingdom | EU adequacy decision for the UK | OK; for high traffic: own EU map server |
| **Hosting** | Everything in transit, technical logs | Processor | Demo: Streamlit Community Cloud (USA) · **Pilot: EU server** | Pilot: EU hosting with DPA | Change before pilot |
| **n8n** (POC) | Question, language, run logs | Processor | *to confirm* (n8n cloud) | DPA; turn off run logs | POC only |
| **Email for consultant hand-over** (POC) | Complex questions | Processor | Demo: Gmail (USA) | Pilot: company email with DPA | Change before pilot |
| **GitHub** | Code only, no personal data | – | USA | Not needed | OK |

## 6. To-do before the pilot

| # | Action | Owner |
|---|---|---|
| 1 | Sign DPAs with OpenAI, LangChain and the hosting provider; check transfer safeguards | Chleo / legal |
| 2 | Move hosting to an EU server; replace the gTTS backup with an approved provider | Developer |
| 3 | Write the privacy notice (Art. 13) and link it in the app | Legal / developer |
| 4 | Ask for explicit consent before the first question if users may share health data (Art. 9(2)(a)) | Developer |
| 5 | Set the shortest retention at OpenAI and LangSmith; turn off n8n run logs | Developer |
| 6 | Add the age note (16+) | Developer |
| 7 | Name a contact for data protection requests and train consultants | Chleo |

## Sources

- GDPR (Regulation (EU) 2016/679): Articles 5, 6, 7, 8, 9, 10, 12–22, 25, 28, 30, 35, 36, 44–46
- `mvp/mvp_documentation.md` (what the app does) · `compliance/eu_ai_act_compliance.md` · `roi_risk_assessment.md`
