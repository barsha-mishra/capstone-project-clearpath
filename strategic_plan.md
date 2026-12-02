# ClearPath – Strategic Deployment and Commercialisation Plan

**In one sentence:** start small with Chleo's own clients, prove that ClearPath answers routine questions correctly and safely, then open it to everyone in Germany, with free answers for everyday questions and paid consultant help for complex cases.

## 1. Phases

| Phase | What happens | Status |
|---|---|---|
| **1. POC** | n8n workflow: sort → answer from official facts → translate, with emergency path, consultant email and error alert. Monitoring with LangSmith | ✅ Done (Round 1, improved in Round 2) |
| **2. MVP** | Streamlit + LangGraph app: text and voice in 12 languages, letter scanner, Near me, personal "Just arrived" roadmap, error handling | ✅ Done (Round 2) |
| **3. Pilot** | 8 weeks with Chleo's own clients (~5,000 questions per month), on an EU server, with a privacy notice and the fact-check step | ⏳ Next |
| **4. Full deployment** | Open to everyone in Germany (~50,000 questions per month after one year), paid consultant help for complex cases | After a "Go" |
| **5. Scale** (optional) | Mobile app, more languages and official sources, B2B partners, later other German-speaking countries | Year 2+ |

## 2. Timeline and milestones

| When | Milestone | What it proves |
|---|---|---|
| Week 0 | ✅ POC and MVP ready | The idea works and can be shown |
| Weeks 1–6 | Build for the pilot: knowledge base (RAG), fact-check step, EU hosting, privacy notice, legal check, staff training | Ready to be used by real people |
| **Week 6** | 🚩 **Pilot start** | Chleo's clients use ClearPath |
| Weeks 7–14 | Pilot: weekly checks in LangSmith, monthly fact update | Real numbers instead of assumptions |
| **Week 14** | 🚩 **Go / Improve / Stop decision** | See section 5 |
| Months 4–6 | Public launch in Germany, paid consultant help | People outside Chleo's clients use it |
| Month 10 | 🚩 **Break-even** (base case, see `roi_risk_assessment.md`) | ClearPath has paid for itself |
| Month 12 | ~50,000 questions per month | It grows without more staff |
| Year 2+ | Mobile app, more languages and sources, partners | Scale |

## 3. Go-to-market

**Buyers and users**

| Group | Who | What they get | Who pays |
|---|---|---|---|
| **Users** | Anyone in Germany with an everyday problem: newcomers, students, workers, families, and Germans too | Free answers 24/7, 12 languages, voice, letter scanner, Near me, Just arrived | Free |
| **Users with complex cases** | People with a dispute, a court letter, a complicated permit | A paid session with a ClearPath consultant | The user |
| **B2B partners** (from phase 4) | Employers hiring from abroad, universities with international students, relocation services | ClearPath for their people, with their logo and a dashboard of common questions | The partner (yearly licence) |

**Channels**
- **Chleo's existing clients** first (pilot): the easiest start, built-in trust
- **Partners** who meet newcomers: employers, universities, language schools, migration advice services
- **Search and AI search visibility:** clear pages for common questions ("register address Germany", "lost passport Germany"), so ClearPath is found on Google and in AI answers
- **Community:** expat groups, word of mouth, a QR code on flyers at universities and partner offices

**Pricing** *(assumptions, to be tested in the pilot)*

| Offer | Price |
|---|---|
| Answers, voice, letter scanner, Near me, Just arrived | **Free** |
| Consultant session (30 min, video or phone) | ~€49 |
| B2B licence for employers and universities | From ~€2 per person per month |

**Differentiator: why ClearPath and not a general chatbot or a city website?**
- ✅ **Official sources only**, with a link on every answer, plus exact deadlines
- 🚨 **Safe by design:** emergencies are never answered by AI
- 🌍 **12 languages + voice**, built for people who don't speak German yet
- 📬 **Explains real letters**: Action needed / Deadline / Just keep
- ✈️ **Personal roadmap** from the airport to German citizenship
- 👤 **A human when needed:** complex cases go to a real consultant
- 🔒 **GDPR and EU AI Act by design:** no account, nothing stored, clear AI transparency

## 4. Stakeholder communication plan

| Stakeholder | What they need to know | How | How often |
|---|---|---|---|
| **Chleo (CEO)** | Progress, KPIs, cost, risks, decisions | Short report + LangSmith / KPI dashboard | Every 2 weeks; decision meeting in week 14 |
| **Consultants** | What ClearPath does and doesn't do, how hand-over works, that it frees time and doesn't replace them | Kick-off, AI literacy training (EU AI Act Art. 4), feedback round | Weekly during the pilot |
| **Users** | It's AI, what happens with their data, where to get human help | AI notice and privacy notice in the app, feedback button | Always visible |
| **Data protection officer / legal** | DPIA, contracts with providers, privacy notice | Review meetings | Before pilot, before launch, at every new feature |
| **IT / operations** | Hosting, monitoring, incidents, model changes | Runbook + error alerts | Ongoing; monthly check |
| **Partners** (phase 4) | Value for their people, usage numbers | Partner report | Quarterly |

## 5. KPIs per phase

**Pilot (weeks 7–14)**

| KPI | Target | |
|---|---|---|
| Routine questions answered without a consultant | ≥ 60% | 🚩 **Go criterion** |
| Emergency questions sent to the emergency path (test set) | 100% | 🚩 **Go criterion** |
| Deadlines exactly right (test set) | 100% | 🚩 **Go criterion** |
| Users who find the answer helpful (short survey) | ≥ 80% | 🚩 **Go criterion** |
| Response time | < 10 seconds | |
| Cost per question | ≤ €0.40 | |
| Serious data protection incidents | 0 | 🚩 **Go criterion** |

**The pilot → full deployment decision (week 14)**

| Result | Decision |
|---|---|
| All 🚩 Go criteria met | **Go:** public launch |
| Most criteria met, problems are fixable | **Improve:** fix and run 4 more weeks |
| Many wrong answers, low trust or a serious incident | **Stop:** only the build and pilot costs are lost |

**Full deployment (months 4–12)**

| KPI | Target |
|---|---|
| Questions per month | ~50,000 by month 12 |
| Cost per question | ~€0.04 |
| Consultant hours on routine questions | –50% compared to before |
| Complex cases that book a paid consultant session | ≥ 2% |
| B2B partners | 3–5 by month 12 |
| Accuracy (monthly test set) | Emergency 100%, deadlines 100% |

**Scale (year 2+):** number of partners, languages and official sources covered, returning users, revenue covering the running cost.

## 6. Commercialisation model

**Model: freemium + human expertise + B2B.**

1. **Free core:** answers, voice, letter scanner, Near me, Just arrived. This builds reach and trust, and it costs very little (about €0.04 per question at scale).
2. **Paid consultant help:** complex cases (about 26% of questions in our synthetic data) are handed over to Chleo's consultants. ClearPath becomes a **source of new clients** for Chleo's existing business.
3. **B2B licences:** employers and universities pay so their people get help faster. This brings steady, predictable revenue.

**Example** *(illustration, not counted in the ROI)*: at 50,000 questions per month, about 13,000 are complex. If 2% of them book a €49 session, that's about **€12,700 per month**, more than five times the running cost (~€2,170 per month).

**How it fits the ROI:** the ROI in `roi_risk_assessment.md` only counts consultant time saved (28% after 12 months, 122% after 36 months). Paid sessions and B2B licences come **on top**.

**Boundary we keep:** ClearPath is **not** sold to authorities to assess or decide on people's applications. That use could make it high-risk under the EU AI Act (see `compliance/eu_ai_act_compliance.md`).

## Sources

- `use_case_definition.md` (success criteria) · `roi_risk_assessment.md` (costs, ROI, risks)
- `cost_estimation/timeline_estimate.md` · `compliance/eu_ai_act_compliance.md` · `compliance/gdpr_documentation.md`
- `data/synthetic_enquiries_2026.csv` (synthetic, clearly labelled)
