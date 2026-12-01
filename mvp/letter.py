import json
import base64
from graph import client, MODEL_NAME

LETTER_PROMPT = """You help people in Germany understand official letters.
Look at the letter in the image and reply ONLY with JSON:
{{
  "status": "ACTION_NEEDED" or "DEADLINE" or "JUST_KEEP",
  "letter_type": "what kind of letter this is",
  "sender": "who sent it",
  "deadline": "the exact deadline as written in the letter, or empty",
  "summary": "2-3 simple sentences: what the letter means",
  "next_steps": ["step 1", "step 2", "step 3"]
}}
Rules:
- status = DEADLINE if there is a date by which the person must act; ACTION_NEEDED if they must act but no date is given; JUST_KEEP if it is only information.
- Copy deadlines and amounts EXACTLY as written. Never guess.
- If the image is not a letter or cannot be read, set letter_type to "unreadable".
- No legal advice. If the letter is a fine, court letter or Bescheid, suggest free advice (Verbraucherzentrale, Beratungshilfe).
- Keep "status" in English. Write all other values in {language}. Keep German office names and add the translation in brackets."""


def explain_letter(image_file, language):
    image_b64 = base64.b64encode(image_file.getvalue()).decode()
    response = client.chat.completions.create(
        model=MODEL_NAME,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": LETTER_PROMPT.format(language=language)},
            {"role": "user", "content": [
                {"type": "text", "text": "Please explain this letter."},
                {"type": "image_url", "image_url": {"url": f"data:{image_file.type};base64,{image_b64}"}},
            ]},
        ],
    )
    return json.loads(response.choices[0].message.content)