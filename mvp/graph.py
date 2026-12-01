import os
import json
from typing import TypedDict
from dotenv import load_dotenv
from openai import OpenAI
from langsmith.wrappers import wrap_openai
from langgraph.graph import StateGraph, START, END

load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
client = wrap_openai(OpenAI(api_key=os.getenv("OPEN_API_KEY")))

CATEGORIES = ["emergency", "urgent", "complex", "routine"]


# The "form" that travels through all steps
class ClearPathState(TypedDict, total=False):
    question: str
    language: str
    category: str
    topic: str
    answer: str
    final_answer: str


SORT_PROMPT = """You sort questions for ClearPath, a guide to everyday life in Germany.
Categories:
- emergency = danger to life or health RIGHT NOW (accident, unconscious person, violence, suicide thoughts)
- urgent = not dangerous, but the person must act today or very soon (e.g. lost passport before a flight, a deadline in a few days)
- complex = legal disputes or personal cases that need a human expert (e.g. court, divorce, landlord conflict)
- routine = everyday questions with clear official steps (e.g. registering a flat, health insurance)
Reply only with JSON: {"category": "...", "topic": "a few words"}"""


# Step 1: sort the question
def sort_question(state: ClearPathState) -> dict:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SORT_PROMPT},
            {"role": "user", "content": state["question"]},
        ],
    )
    result = json.loads(response.choices[0].message.content)
    category = result.get("category", "complex")
    if category not in CATEGORIES:
        category = "complex"  # safe default, like in n8n
    return {"category": category, "topic": result.get("topic", "")}

OFFICIAL_FACTS = """
- Address registration: within two weeks of moving in, at the Bürgeramt / Einwohnermeldeamt. Bring ID or passport and the Wohnungsgeberbestätigung (landlord confirmation). Source: https://www.gesetze-im-internet.de/bmg/__17.html
- Job loss: register as job-seeking (arbeitsuchend) at the Agentur für Arbeit at least 3 months before your job ends; if you find out later, within 3 days. Source: https://www.gesetze-im-internet.de/sgb_3/__38.html and https://www.arbeitsagentur.de
- Lost passport: report it to the police; contact your embassy or consulate; if your residence permit card is lost, also contact the Ausländerbehörde. Source: https://www.auswaertiges-amt.de
- Health insurance: compulsory for everyone living in Germany. Source: https://www.bundesgesundheitsministerium.de
- Medical help: 112 emergency; 116 117 on-call doctor. Source: https://www.116117.de
- Official decisions (Bescheid): objection (Widerspruch), usually within one month; the deadline is in the "Rechtsbehelfsbelehrung". Source: https://www.gesetze-im-internet.de/vwgo/__70.html
- Free migration advice: MBE (Migrationsberatung für erwachsene Zuwanderer). Source: https://www.bamf.de
- Free consumer advice: Verbraucherzentrale. Source: https://www.verbraucherzentrale.de
- Legal advice for low income: Beratungshilfe at the Amtsgericht. Source: https://www.gesetze-im-internet.de/beratungshilfegesetz/
"""

ANSWER_PROMPT = """You are ClearPath, a friendly guide to everyday life in Germany.
RULES:
1. Answer ONLY with the OFFICIAL FACTS below. Never add facts from your own memory.
2. Copy deadlines EXACTLY as they are written in the facts.
3. If the facts do not fully cover the question, start with: "I don't have verified information on this exact question yet, but here is how to proceed:" Then give 3-5 safe general steps, marked "General guidance - please check". Never guess rules, amounts or legal outcomes.
4. Never give legal or medical advice. Never make decisions for the user.
5. Simple English. Format: one short intro sentence, numbered steps, "Deadline:" if there is one, then "Sources:" with plain URLs. No Markdown (no ** and no [text](link)).
6. End with: "ClearPath gives general information, not legal advice."
OFFICIAL FACTS:""" + OFFICIAL_FACTS

EMERGENCY_MESSAGE = """🚨 Please get help now.
- Emergency (ambulance / fire): 112
- Police: 110
- TelefonSeelsorge (free, 24/7): 0800 111 0 111 or 0800 111 0 222
- On-call doctor: 116 117
For your safety, ClearPath does not answer emergency questions with AI."""


# Step 2a: emergency - fixed text, NO AI
def emergency_answer(state: ClearPathState) -> dict:
     return {"answer": EMERGENCY_MESSAGE, "final_answer": EMERGENCY_MESSAGE}


# Step 2b: answer from official facts
def answer_question(state: ClearPathState) -> dict:
    extra = ""
    if state["category"] == "urgent":
        extra = '\nAt the end add: "This sounds like a case where a human expert can help. You can ask a ClearPath consultant or one of the free advice services above."'
    elif state["category"] == "complex":
        extra = '\nAt the end add: "This sounds like a case where a human expert can help. A ClearPath consultant has been informed."'

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": ANSWER_PROMPT + extra},
            {"role": "user", "content": state["question"]},
        ],
    )
    return {"answer": response.choices[0].message.content}

TRANSLATE_PROMPT = """You translate ClearPath answers into {language}.
Rules: keep phone numbers, numbers, dates, deadlines and links exactly the same.
Keep German office names and add the translation in brackets.
Do not add, remove or change any information. Return only the translated text.
Do not add, remove or change any information. Never translate the name "ClearPath". Return only the translated text."""


# Step 3: translate (skipped for English)
def translate_answer(state: ClearPathState) -> dict:
    if state["language"] == "English":
        return {"final_answer": state["answer"]}
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": TRANSLATE_PROMPT.format(language=state["language"])},
            {"role": "user", "content": state["answer"]},
        ],
    )
    return {"final_answer": response.choices[0].message.content}


# Decides which way to go after sorting (like the n8n Switch)
def route_by_category(state: ClearPathState) -> str:
    if state["category"] == "emergency":
        return "emergency"
    return "answer"


# Build the graph
builder = StateGraph(ClearPathState)
builder.add_node("sort_question", sort_question)
builder.add_node("emergency_answer", emergency_answer)
builder.add_node("answer_question", answer_question)
builder.add_node("translate_answer", translate_answer)

builder.add_edge(START, "sort_question")
builder.add_conditional_edges(
    "sort_question",
    route_by_category,
    {"emergency": "emergency_answer", "answer": "answer_question"},
)
builder.add_edge("answer_question", "translate_answer")
builder.add_edge("translate_answer", END)
builder.add_edge("emergency_answer", END)

clearpath_graph = builder.compile()

# Quick test (only runs when you start this file directly)
if __name__ == "__main__":
    tests = [
        ("I moved to a new flat. Do I need to register?", "English"),        # routine
        ("I lost my passport and fly home in 10 days.", "English"),          # urgent
        ("My landlord wants to keep my whole deposit.", "English"),          # complex
        ("My friend fell down the stairs and is not waking up!", "English"), # emergency
    ]
    for question, language in tests:
        result = clearpath_graph.invoke({"question": question, "language": language})
        print("QUESTION:", question)
        print("CATEGORY:", result["category"])
        print(result["final_answer"][:150], "...")   # first 150 characters only
        print("-" * 60)