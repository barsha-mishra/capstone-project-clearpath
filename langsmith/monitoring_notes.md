# ClearPath – LangSmith Monitoring Sample

## 1. Why monitoring?

Chleo's biggest fear is that AI is a "black box". LangSmith records every step of every answer: what went in, what came out, how long it took, how many tokens were used and what it cost. This way every answer can be checked and explained.

## 2. What I tested

The script `clearpath_tracing.py` sends 5 synthetic test questions through a small version of the ClearPath flow:

1. **Sort question** → emergency / complex / routine
2. **Answer from official facts** → only if it is not an emergency (emergencies get a fixed 112 / 110 message, no AI answer)

Model: gpt-4o-mini (set in `.env` as `MODEL_NAME`, so it can be changed easily).

## 3. What monitoring found

**Finding 1 – Wrong category caught and fixed**
In one run, "I lost my passport and fly home in 10 days" was sorted as **emergency**. The user would only have seen "call 112", which is wrong.
- Cause: the sorting prompt was too short and had no definitions.
- Fix: I added a clear definition for each category (with examples).
- Result: the same question is now sorted as **routine** and gets real steps.

![Wrong category](trace_wrong_category.png)
![Fixed category](trace_fixed_category.png)

**Finding 2 – Small fact mistakes**
The job-loss answer said "register within 3 days of losing your job". The official rule is "at least 3 months before the job ends, or within 3 days after you find out". The AI also sometimes adds extra steps that are not in the facts.
→ The MVP will have a fact-check step that compares each answer with its sources before showing it.

Without monitoring, neither mistake would have been noticed.

## 4. Speed and cost (passport question)

| Step | Time | Tokens |
|---|---|---|
| 1. Sort question | 0.62 s | 111 |
| 2. Answer from official facts | 1.55 s | 302 |
| **Total** | **~2.2 s** | **~413** |

**Cost per question: about $0.0001** (LangSmith shows $0.0000993).

| Questions | AI cost |
|---|---|
| 1,000 | ~$0.10 |
| 100,000 | ~$10 |

Note: the n8n POC has a 3rd AI step (translation), so the real cost is a bit higher (~$0.00015 per question). The AI calls are very cheap. The main costs are people and hosting (see `cost_estimation/`).

![Runs overview](runs_overview.png)

## 5. How to run it

1. Add your keys to `.env` (see `.env.example`).
2. If your LangSmith account is in the EU, add: `LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com` (without it, you get a "403 Forbidden" error).
3. Run: `python langsmith/clearpath_tracing.py`
4. Open LangSmith → Tracing Projects → **clearpath**.

## 6. Next steps (MVP, Round 2)

- Trace every step of the LangGraph app (sort, search sources, answer, fact-check, translate).
- A small test set of questions with expected categories, run after every prompt change.
- An alert if cost or response time suddenly goes up.