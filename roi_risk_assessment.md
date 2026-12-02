# ClearPath – ROI and Risk Assessment

All money values in euros. Calculated on 2 December 2026. The calculation script is simple: costs and benefits are added month by month.

## Part 1: ROI

### 1.1 Assumptions

| # | Assumption | Value | Source / reason |
|---|---|---|---|
| A1 | Questions per month to Chleo's company | 3,000 | Assumption for a medium company with ~80 employees, to be measured in the pilot |
| A2 | Consultant hours spent on routine questions | 163 hours per 1,000 questions | Synthetic data (`data/synthetic_enquiries_2026.csv`) |
| A3 | Share of routine work ClearPath takes over | 60% | Success target (`use_case_definition.md`), close to the 64% routine share in the synthetic data |
| A4 | Cost of one working hour | €45 | Destatis, labour costs per hour worked in Germany, 2025 |
| A5 | Share of freed time that becomes real value | 50% | Conservative: no one is dismissed, part of the freed time goes into other work |
| A6 | One-time build cost | €25,400 | `cost_estimation/cost_analysis.md` |
| A7 | Running cost per month: pilot / after pilot | €1,760 / €2,170 | `cost_estimation/cost_analysis.md` (AI, hosting, tools, fact checking) |
| A8 | Timeline | Months 1–2 build, months 3–4 pilot, from month 5 full use | `cost_estimation/timeline_estimate.md` |
| A9 | Benefit during the pilot | 50% of the full benefit | Fewer users and careful start |

### 1.2 Upfront costs

| Item | Cost |
|---|---|
| Building the product (26 days × €800) | €20,800 |
| Buffer for surprises (15%) | €3,120 |
| Legal check (Rechtsdienstleistungsgesetz, GDPR) | €1,500 |
| **Total upfront** | **~€25,400** |

### 1.3 Ongoing costs (per month)

| Item | Pilot | After pilot |
|---|---|---|
| AI (text + voice) | ~€22 | ~€215 |
| n8n, LangSmith, EU hosting | ~€139 | ~€359 |
| Fact checking by a consultant (2 days) | €1,600 | €1,600 |
| **Total per month** | **~€1,760** | **~€2,170** |

The AI itself is the smallest cost. Most of the money goes into keeping the facts correct.

### 1.4 Business value

| Step | Calculation | Result |
|---|---|---|
| Routine consultant hours per month | 3,000 × 163 / 1,000 | 489 hours |
| Hours ClearPath takes over | 489 × 60% | **293 hours** |
| Value of these hours | 293 × €45 | €13,203 |
| **Value counted in the ROI** | €13,203 × 50% | **€6,601 per month** |

**In simple words:** 293 hours is about the work time of **2 full-time consultants** every month (one full-time person works about 160 hours a month). They can now focus on the hard cases.

### 1.5 How Chleo benefits (overview)

| Benefit | What it means for Chleo | Counted in the ROI? |
|---|---|---|
| ⏱️ **Time saved** | About 2 full-time consultants freed for complex cases | ✅ Yes (50% of it) |
| 🌙 **Answers 24/7** | 48% of questions arrive outside office hours (synthetic data) and now get an answer right away | ❌ Extra upside |
| 🌍 **12 languages without new staff** | Clients who speak Hindi, Arabic, Ukrainian, Turkish… get help without hiring new consultants | ❌ Extra upside |
| ⚡ **Faster answers** | About 2 seconds instead of waiting for a call-back | ❌ Extra upside |
| 📈 **Grows without more staff** | Cost per question falls from about €0.35 (pilot) to €0.04 (after one year) | ❌ Extra upside |
| 💼 **New clients** | Free answers for routine questions, paid consultant help for complex cases (see `strategic_plan.md`) | ❌ Extra upside |
| ✅ **Fewer mistakes** | Fewer missed deadlines and wrong visits to offices | ❌ Extra upside |
| 🔍 **No black box** | Every answer can be traced in LangSmith: what went in, what came out, the cost | ❌ Trust, not money |
| 😊 **Happier consultants** | Less repetitive work, more interesting cases | ❌ Extra upside |

Only the time saved is counted, so the ROI is **careful, not exaggerated**.

### 1.6 ROI for 12 and 36 months

`ROI = (Net Benefit / Total Cost) × 100`

| | 12 months | 36 months |
|---|---|---|
| Total cost | €46,280 | €98,360 |
| Total benefit | €59,413 | €217,849 |
| Net benefit | €13,133 | €119,489 |
| **ROI** | **28%** | **122%** |

### 1.7 Break-even

ClearPath **pays for itself in month 10**: from then on, the total benefit is higher than the total cost.

### 1.8 What if it goes worse or better?

| Scenario | ClearPath takes over | ROI 12 months | ROI 36 months | Break-even |
|---|---|---|---|---|
| Worst case | 30% | –36% | 11% | Month 27 |
| **Base case** | **60%** | **28%** | **122%** | **Month 10** |
| Best case | 80% | 71% | 195% | Month 8 |

**Even in the worst case, ClearPath pays back within 3 years.** The pilot (months 3–4) shows which scenario is real, before most of the money is spent.

## Part 2: Risk matrix

**Scores:** Likelihood (L) and Impact (I) from 1 (very low) to 5 (very high). **Risk score = L × I** (1–25). 🔴 15–25 high · 🟠 8–14 medium · 🟢 1–7 low

| # | Risk | Type | L | I | Score | Mitigation (what we do) |
|---|---|---|---|---|---|---|
| R1 | The AI gives a **wrong or outdated answer** (e.g. a wrong deadline) | Technical | 3 | 5 | 🔴 15 | Answers only from official facts with sources · deadlines copied exactly · fact-check step in the next version · monthly fact update by a consultant · LangSmith monitoring |
| R2 | An **emergency** is not recognised as one | Ethical / safety | 2 | 5 | 🟠 10 | Emergency numbers always visible in the sidebar · unclear cases go to "complex" · emergency test set before every release · emergencies never answered by AI |
| R3 | ClearPath is seen as **giving legal advice** (Rechtsdienstleistungsgesetz) | Regulatory | 2 | 4 | 🟠 8 | "General information, not legal advice" on every answer · no decisions for users · complex cases go to humans · legal check before launch |
| R4 | **Personal data** in questions, voice or letters (GDPR) | Regulatory | 3 | 4 | 🟠 12 | No accounts, nothing stored · users asked to cover names and ID numbers · data processing agreements with OpenAI and other providers · EU hosting · see `compliance/gdpr_documentation.md` |
| R5 | **Translation errors** change the meaning | Technical | 3 | 3 | 🟠 9 | Answer created and checked once, then translated · numbers, dates and links never changed · German office names kept · user feedback per language in the pilot |
| R6 | **Unfair or biased answers** for some groups | Ethical | 2 | 4 | 🟠 8 | Same official facts for everyone · no profiling · test questions from different groups and languages · user feedback |
| R7 | **AI provider changes or retires a model**, or raises prices | Operational | 3 | 3 | 🟠 9 | Model names as settings (`MODEL_NAME`) · error handling and backup voice · AI is only about 10% of the running cost |
| R8 | **Users trust the AI too much** and skip the official source | Ethical | 3 | 3 | 🟠 9 | Clear AI label · "please check important details" · source link on every answer |
| R9 | **Consultants resist** the tool or fear for their jobs | Operational | 2 | 3 | 🟢 6 | Freed time goes to complex cases, not job cuts · consultants involved in the pilot and in fact checking |
| R10 | **Outside services fail** (OpenAI, map service) | Technical | 3 | 2 | 🟢 6 | Friendly error messages · backup voice · timeouts · emergency numbers always shown |

**Highest risk: R1 (wrong answers).** That's why most of the running cost goes into fact checking, and why the next version adds a separate fact-check step.

## Sources

- Destatis: labour costs per hour worked in Germany, 2025 (€45)
- `cost_estimation/cost_analysis.md` and `cost_estimation/timeline_estimate.md` (Round 1)
- `data/synthetic_enquiries_2026.csv` (synthetic, clearly labelled)
- `use_case_definition.md` (success targets)
