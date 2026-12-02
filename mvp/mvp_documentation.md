# ClearPath – MVP Documentation

**ClearPath** is a working app that helps anyone in Germany with everyday problems. People ask by text or voice, in 12 languages, and get clear steps from official sources. They can also scan an official letter, find important places nearby, and get a personal checklist for arriving and settling in Germany.

![ClearPath app](app_overview.png)

## 1. What the MVP can do

| Feature | What the user does | What ClearPath does | AI? |
|---|---|---|---|
| 💬 **Ask a question** | Types or speaks a question, picks a language | Sorts it (routine / urgent / complex / emergency) and gives numbered steps with official sources | Yes |
| 🎤 **Voice** | Speaks the question, can tick "Read the answer out loud" | Turns speech into text, reads the answer aloud in the chosen language | Yes |
| 🧩 **Topic tiles** | Taps a topic (Work, Health, Documents…) | Fills in an example question | No |
| 📬 **Scan a letter** | Uploads a photo of an official letter | Explains what it is, who sent it, and shows 🔴 Action needed / 🟠 Deadline / 🟢 Just keep, plus next steps | Yes |
| 📍 **Near me** | Types a postcode or city, picks a type (doctor, pharmacy, Kita…) | Shows the 10 closest places as a list and on a map | No |
| ✈️ **Just arrived** | Picks purpose (travel, study, work, job search, settle permanently), citizenship, family, airport and city | A **personal** checklist: what to bring to the airport, how to get to the city, registration step by step with the nearest Bürgeramt, how to stay legal (with the nearest Ausländerbehörde), first month, family and children. For "Settle permanently": a roadmap in 4 stages up to German citizenship | No |
| 🚨 **Emergency** | Always visible in the sidebar | 112, 110, 116 117, TelefonSeelsorge (tap to call on a phone) | No |

**Languages (12):** English, German, Hindi, Ukrainian, Turkish, Arabic, Polish, Romanian, French, Spanish, Chinese (Mandarin), Japanese. Ukrainian and Romanian were added after the Round 1 feedback, because they are the 2nd and 4th largest foreign groups in Germany (Destatis 2025).

**We use AI only where it helps.** "Near me" uses real map data and "Just arrived" uses fixed rules from official sources. This way the AI can never invent an address or a step.

## 2. How it works

```
User (text or voice) ──► Streamlit app (mvp/app.py)
                              │
                              ▼
                  LangGraph brain (mvp/graph.py)
        START → sort_question ─┬─ emergency → fixed emergency text (no AI) → END
                               └─ routine / urgent / complex
                                         → answer_question (official facts only)
                                         → translate_answer → END
```

- **sort_question:** gpt-4o-mini sorts the question into 4 categories. Unknown result → "complex" (the safe choice).
- **answer_question:** answers **only** from a list of official facts, copies deadlines exactly, adds sources, never gives legal or medical advice. If the facts do not cover the question, the user still gets safe general steps marked "General guidance – please check".
- **translate_answer:** translates into the chosen language. Numbers, deadlines and links stay the same, German office names are kept with a translation in brackets, and the name "ClearPath" is never translated.
- **Emergency:** never answered by AI. Only fixed emergency numbers are shown.

| File | What it does |
|---|---|
| `mvp/app.py` | The Streamlit app: layout, tabs, error messages |
| `mvp/graph.py` | The LangGraph brain: sort → answer → translate |
| `mvp/voice.py` | Speech-to-text and text-to-speech (with a free backup voice) |
| `mvp/letter.py` | Reads a letter photo and explains it |
| `mvp/nearby.py` | Finds places near a postcode (OpenStreetMap) |
| `mvp/arrival.py` | The rules for the personal "Just arrived" checklist (no AI) |
| `.streamlit/config.toml` | Colours of the app |

## 3. How to install and run it

**You need:** Python 3.11, an OpenAI API key, and (optional) a LangSmith API key.

1. **Get the code**
   ```
   git clone https://github.com/barsha-mishra/capstone-project-clearpath.git
   cd capstone-project-clearpath
   ```
2. **Install the packages**
   ```
   pip install -r requirements.txt
   ```
3. **Add your keys:** copy `.env.example` to `.env` and fill in your own keys. If your LangSmith account is in the EU, keep the line `LANGSMITH_ENDPOINT=https://eu.api.smith.langchain.com`.
4. **Start the app** (from the main project folder, so the colours load):
   ```
   streamlit run mvp/app.py
   ```
5. Open **http://localhost:8501** in your browser.

**Test it quickly:** tap the "Health" tile → "Get my answer". For the letter scanner, use the synthetic sample letters in `data/sample_letters/`.

## 4. Safety and error handling

| Situation | What the user sees |
|---|---|
| OpenAI is down, key is wrong, or the model was removed | "Sorry, ClearPath can't answer right now… In an emergency, call 112." The app does not crash. |
| Empty or very short question | "Please type or say your problem in a few words." |
| The OpenAI voice is not available | ClearPath switches automatically to a free backup voice (gTTS). If that fails too, the written answer stays. |
| Letter photo cannot be read | "Please upload a clear, straight photo." |
| Postcode not found / no places nearby / map service busy | A clear message for each case |

![Error handling test](test_error_handling.png)

**Model names are settings, not code.** `MODEL_NAME`, `TRANSCRIBE_MODEL` and `TTS_MODEL` can be changed in `.env`. If OpenAI retires a model (some speech models are planned to be removed in February 2027), only one line has to change.

## 5. Privacy (GDPR) in the app

- **No account, no login, no database.** Questions, voice recordings, letters and checklist ticks are not stored by ClearPath.
- **"Near me" uses only the postcode or city the user types.** No GPS.
- **Letter scanner tip:** users are asked to cover their name, address and ID numbers before uploading (data minimisation).
- **Third parties:** questions, voice and letter photos are sent to OpenAI to create the answer. In this demo, the backup voice sends the answer text to Google (gTTS), and "Near me" sends the postcode to OpenStreetMap. See `compliance/gdpr_documentation.md`.
- **Transparency (EU AI Act):** the app says clearly that answers are created by AI, and explains in the sidebar how ClearPath works.

## 6. Tests

| # | Test | Result |
|---|---|---|
| 1 | Routine question (address registration) in Hindi | ✅ Steps, 2-week deadline, source link, German office names kept |
| 2 | Urgent question (lost passport before a flight) | ✅ Sorted as **urgent**, answer starts with "Act today" |
| 3 | Complex question (landlord keeps deposit) | ✅ General guidance + free advice services |
| 4 | Emergency question | ✅ Only emergency numbers, no AI answer |
| 5 | Spoken question | ✅ Correctly understood and shown as "You asked: …" |
| 6 | Read answer aloud in Hindi | ✅ Works with the backup voice |
| 7 | Letter with a deadline | ✅ 🟠 Deadline 15.12.2026 |
| 8 | Letter to just keep | ✅ 🟢 Just keep |
| 9 | Near me: pharmacies near 10115 | ✅ 10 places, sorted by distance, on a map |
| 10 | Just arrived: all 13,440 combinations of answers (purpose, citizenship, family, permit, years…) | ✅ Each builds a checklist with no empty parts; only steps that apply are shown |
| 10b | Just arrived: student from India, Frankfurt → Heidelberg | ✅ D visa for study, train to Heidelberg, 140-day work limit, path to settlement and citizenship |
| 10c | Just arrived: EU citizen living in Germany for 5+ years | ✅ "You already have the permanent right of residence", "You may apply now" for citizenship |
| 11 | Broken model name (error test) | ✅ Friendly error message, no crash |

![Letter with deadline](test_letter_deadline.png)
![Letter to just keep](test_letter_just_keep.png)
![Near me](test_near_me.png)
![Just arrived](test_just_arrived.png)

## 7. From POC to MVP

The Round 1 n8n POC (see `poc/`) proved the core idea: sort the question, answer from official facts, translate. The MVP keeps that same flow in LangGraph and adds:

- the **urgent** category and a stricter **deadline rule** (from the Round 1 feedback)
- **12 languages** instead of 10
- **voice** in and out
- the **letter scanner**, **Near me** and **Just arrived**
- a colourful design based on the ClearPath mockup: coloured tabs and topic tiles, answer cards with a category badge and clickable source buttons, a status ticket for letters, and emergency numbers always visible

## 8. Limits and next steps

| Limit today | Next step |
|---|---|
| The official facts are written by hand (9 topics) | A knowledge base of official German sources (RAG) |
| No separate fact-check step (the deadline rule is in the prompt) | A second AI step that checks each answer and its deadlines against the sources |
| The MVP does not send an email to a consultant (the n8n POC did) | Connect the "complex" path to a consultant inbox or booking tool |
| The backup voice (gTTS) sends text to Google | Use one approved voice provider with a data processing agreement |
| The checklist, the letter labels and the place types are shown in English | Translate all fixed texts into the 12 languages and check them once |
| The "Just arrived" rules (visas, permits, deadlines) are written by hand and can change | Check them every month together with the official facts, and add more special cases (e.g. EU Blue Card holders from other EU countries) |
| OpenStreetMap data can miss places or house numbers | Add official sources (e.g. the 116117 doctor search) |
| On a phone, Streamlit hides the sidebar with the emergency numbers | A mobile app with emergency numbers always on screen |
| Runs on a local computer | EU hosting for the pilot (see `cost_estimation/`) |
