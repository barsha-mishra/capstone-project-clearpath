import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from langsmith import traceable
from langsmith.wrappers import wrap_openai

load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")

# wrap_openai = every AI call is recorded in LangSmith (tokens, cost, time)
client = wrap_openai(OpenAI(api_key=os.getenv("OPEN_API_KEY")))

FACTS = """
- Address registration: within two weeks at the Bürgeramt. Source: https://www.gesetze-im-internet.de/bmg/__17.html
- Job loss: register as job-seeking at least 3 months before the job ends, or within 3 days if you find out later. Source: https://www.gesetze-im-internet.de/sgb_3/__38.html
- Lost passport: report to the police and contact your embassy. Source: https://www.auswaertiges-amt.de
- Medical help: 112 emergency, 116 117 on-call doctor. Source: https://www.116117.de
- Free consumer advice: Verbraucherzentrale. Source: https://www.verbraucherzentrale.de
"""


@traceable(name="1. Sort question")
def sort_question(question):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": "Sort the question for ClearPath, a guide to everyday life in Germany. emergency = danger to life or health RIGHT NOW (accident, unconscious person, violence, suicide thoughts). complex = legal disputes or personal cases that need a human expert. routine = everyday admin or practical questions with clear official steps (e.g. lost passport, registration, job loss). Reply only with JSON: {\"category\": \"...\"}"},
            {"role": "user", "content": question},
        ],
    )
    return json.loads(response.choices[0].message.content)


@traceable(name="2. Answer from official facts")
def answer_question(question):
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are ClearPath. Answer ONLY with these official facts, in simple English, with numbered steps and source links. If the facts do not cover the question, give safe general steps. No legal or medical advice.\nOFFICIAL FACTS:" + FACTS},
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content


@traceable(name="ClearPath question")
def clearpath(question):
    category = sort_question(question)["category"]
    if category == "emergency":
        return "Please call 112 (ambulance/fire) or 110 (police) now."
    return answer_question(question)


# Synthetic test questions (no real personal data)
QUESTIONS = [
    "I moved to a new flat in Munich. Do I need to register?",
    "I lost my job today. What should I do first?",
    "I lost my passport and fly home in 10 days.",
    "My friend fell down the stairs and is not waking up!",
    "My landlord wants to keep my whole deposit. What can I do?",
]

for q in QUESTIONS:
    print("QUESTION:", q)
    print("ANSWER:", clearpath(q))
    print("-" * 60)