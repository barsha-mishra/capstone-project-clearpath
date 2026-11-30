# ClearPath – n8n Proof of Concept (POC)

## 1. What it does

This POC shows the core idea of ClearPath: a person asks an everyday question about life in Germany, and gets clear steps from official sources, in their own language.

The workflow decides first what kind of question it is:
- **Emergency** → no AI answer, only emergency numbers (112 / 110)
- **Complex** → the person still gets general guidance, and a human consultant is informed by email
- **Routine** → a step-by-step answer based only on official facts, with source links

It covers **Use Case 1 (Ask anything)** from `research/use_cases.md`.

## 2. How it works

| Step | Node | What it does |
|---|---|---|
| 1 | On form submission | The user types a question and picks one of 10 languages |
| 2 | Check question | Stops empty or too short questions (fewer than 5 characters) → "Ask again" message |
| 3 | Sort question (AI) | gpt-4o-mini sorts the question into emergency / complex / routine (JSON output) |
| 4 | Route by category | Sends the question to the right branch. Unknown result → Complex (the safe choice) |
| 5a | Emergency message | Shows 112, 110, TelefonSeelsorge and 116 117. No AI answer |
| 5b | Notify consultant | Sends an email to a consultant with the question, language, topic and reason |
| 6 | Answer from official facts | gpt-4o-mini writes the answer **only** from a list of official facts, with sources |
| 7 | Translate answer | Translates the answer into the chosen language. Numbers, dates and links stay the same |
| 8 | Show answer | Shows the final answer to the user |

**Extra:** a separate workflow, **ClearPath – Error alert**, sends an email if any step fails.

![Workflow canvas](workflow_canvas.png)

## 3. Tests

I tested all 4 paths of the workflow.

| # | Path | What I asked | What happened | Result |
|---|---|---|---|---|
| 1 | Routine | A question about registering a new flat, in **Hindi** | Answer with numbered steps, the 2-week deadline and the official source link, translated into Hindi | ✅ Passed |
| 2 | Complex | [My residence permit was refused and I got a letter saying I must leave Germany. What can I do?] | The user got general guidance + a note that a consultant was informed. The consultant received an email | ✅ Passed |
| 3 | Emergency | "My friend fell down the stairs and is not waking up!" | No AI answer. Only emergency numbers were shown | ✅ Passed |
| 4 | Empty | An empty question | The "Ask again" message was shown. No AI was used, so no cost | ✅ Passed |

### Test 1 – Routine question (Hindi)
![Routine test in Hindi](test1_routine_hindi.png)

### Test 2 – Complex question
![Complex test – answer](test2_complex_answer.png)
![Complex test – consultant email](test2_complex_email.png)

### Test 3 – Emergency
![Emergency test](test3_emergency.png)

### Test 4 – Empty question
![Empty question test](test4_empty.png)

## 4. Safety & privacy

**Safety**
- **Emergencies are never answered by AI.** The user only sees fixed emergency numbers (112, 110, TelefonSeelsorge, 116 117).
- **Answers come only from official facts.** The AI is told not to use its own memory. Every answer ends with source links.
- **No legal or medical advice.** Every answer ends with: "ClearPath gives general information, not legal advice."
- **Never a dead end.** If the facts don't cover the question, the user still gets safe general steps and free advice services.
- **Errors are not hidden.** If any step fails, the "Error alert" workflow sends an email.

**Privacy (GDPR)**
- **No account, no name, no email** is asked from the user. Only the question and the language.
- **Only test data was used**, no real personal data.
- **API keys are not in this repo.** n8n does not export them, and the email addresses were replaced with placeholders.
- **Honest note:** n8n keeps a log of each run, and the question is sent to OpenAI to create the answer. In the real product, run logs would be turned off or deleted automatically, and users would be told this clearly before they ask.

**EU AI Act**
ClearPath only **informs**. It never makes decisions about people, so it is limited risk. The form says clearly that answers are made by AI (transparency, Art. 50).

## 5. Limits of this POC (and how the MVP fixes them)

This is a proof of concept, not the final product. During the tests I found these limits:

| Limit | What I saw | How the MVP (Round 2) fixes it |
|---|---|---|
| The AI sometimes adds small extra steps | In test 1, it added "Complete the registration form if required", which was not in the facts | A second AI step checks the answer against the sources before it is shown |
| A label was missing | The "General guidance – please check" label did not appear in test 2 | The same check step makes sure the label is always there |
| Only a few facts | The official facts are written by hand inside the prompt (9 topics) | A RAG database with many official German sources |
| Emergency message only in English | The emergency text is fixed and not translated | Prepared, checked emergency texts in all 10 languages (no AI) |
| Text only | No voice, no letter scanner, no "Near me" | Voice (Whisper + TTS), post scanner and map in the Streamlit app |
| Error alert only for live runs | The error email works only when the workflow is published, not for manual tests | Monitoring with LangSmith for every run |

## 6. How to run it

1. In n8n, click **Create workflow → … → Import from File** and choose `workflow.json`.
2. Do the same for `error_workflow.json`.
3. Add your own credentials:
   - **OpenAI** → in the 3 OpenAI nodes (Sort question, Answer from official facts, Translate answer)
   - **SMTP (email)** → in "Notify consultant" and in the error workflow
4. Replace `your-email@example.com` and `consultant-email@example.com` with real email addresses.
5. Publish **ClearPath – Error alert**, then in **ClearPath POC → Settings → Error workflow**, choose it.
6. Open the form link from **On form submission** and ask a question.

**Model:** gpt-4o-mini. If this model is retired, only the model name in the 3 OpenAI nodes has to be changed.