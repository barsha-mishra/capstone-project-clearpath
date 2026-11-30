# Round 1 Decision

**Final decision: KEEP** ✅ – ClearPath stays the use case, with improvements from the Round 1 feedback.

**Round 1 score:** 83 / 100 (+ up to 7 for this decision file)

## Why I keep ClearPath

1. **The problem is real and measured.** Official Destatis data shows that people struggle most with understanding the law and finding information.
2. **The proof of concept works.** All 4 paths were tested successfully, with safe defaults (unknown → consultant, emergency → no AI).
3. **Monitoring works as it should.** LangSmith found a real mistake (lost passport sorted as an emergency), and the fix was shown in a second trace.
4. **It is fast and cheap.** About 2 seconds and $0.0001 per question. The AI is less than 2% of the running costs.

## Teacher feedback and what I will change

| # | Feedback | What I will change | When |
|---|---|---|---|
| 1 | Link between national numbers and Chleo's company is an assumption | Clearly label the routine-question share as an assumption and test it in the pilot | Round 2 |
| 2 | The dashboard shows the problem, but not the solution | Add a small "POC results" section (4/4 tests passed, ~2 seconds, ~$0.0001 per question) | Round 2 |
| 3 | Only 5 test questions, facts written by hand | Bigger test set in LangSmith + knowledge base with official sources (RAG) | Round 2 |
| 4 | Images not showing (`.png.png`) and Tableau link not clickable | **Fixed** ✅ | Done |

## Ideas from the feedback I will use

| Idea | What I will do |
|---|---|
| **Languages based on my own data** | Add **Ukrainian** (1.41 million) and **Romanian** (0.90 million), the 2nd and 4th largest groups in 2025, so ClearPath supports **12 languages**. |
| **"Urgent" is not "emergency"** | Add a 4th category, **urgent: act today** (e.g. lost passport before a flight), with fast steps and no emergency message. |
| **AI takes the easy questions, consultants the hard ones** | Add one sentence to the dashboard: ID documents and moving home are among the least difficult situations, court cases and divorce the hardest. ClearPath answers the routine questions, so consultants have time for the hard cases. |
| **Who pays for ClearPath?** | Business model for Round 2: free answers for routine questions, paid consultant help for complex cases, which brings new clients to Chleo. |
| **Deadlines matter most** | Add a deadline check to the MVP fact-check step: "is the deadline in the answer exactly right?" |