import html
import random
import re
import streamlit as st
from graph import clearpath_graph
from voice import speech_to_text, text_to_speech
from letter import explain_letter
from nearby import PLACE_TYPES, find_location, find_places
from arrival import (PURPOSES, CITIZENSHIPS, FAMILIES, AIRPORTS, PATHS, JOINING, CITIES, YEARS,
                     EU, NEW_HERE, LIVE_HERE, build_checklist, clean_city)

LANGUAGES = [
    "English", "German", "Hindi", "Ukrainian", "Turkish", "Arabic", "Polish",
    "Romanian", "French", "Spanish", "Chinese (Mandarin)", "Japanese",
]

# Topic tiles: label, icon, example questions
# Each click on a tile picks a different example from its list.
TOPICS = [
    ("Just arrived", ":material/flight_land:", [
        "I just arrived in Germany. What do I need to do first?",
        "How do I register my address (Anmeldung)?",
        "How do I open a bank account in Germany?",
        "How do I get a German SIM card?",
        "Do I need a tax ID, and how do I get it?",
        "How do I find a flat in Germany?",
        "How does public transport work, and which ticket should I buy?",
        "How do I get my residence permit after arriving?",
        "Where can I learn German for free or cheaply?",
        "How do I sign up for health insurance?",
    ]),
    ("Documents", ":material/badge:", [
        "I moved to a new flat. Do I need to register?",
        "My residence permit expires soon. What should I do?",
        "How do I get a certificate of registration (Meldebescheinigung)?",
        "How do I exchange my foreign driving licence?",
        "Where do I get an appointment at the Ausländerbehörde?",
        "How do I get a certified translation of my documents?",
        "I got married. Which documents do I need to update?",
        "How do I get a birth certificate for my baby born in Germany?",
        "How do I deregister when I leave Germany?",
        "Where do I find my tax ID number?",
    ]),
    ("Work", ":material/work:", [
        "I just found out my job ends next month. What should I do?",
        "How do I register as a job seeker?",
        "My employer has not paid my salary. What can I do?",
        "How many vacation days do I get by law?",
        "What is the minimum wage in Germany?",
        "Can I work part-time as a student?",
        "How do I get my foreign degree recognised?",
        "I am sick. What do I need to send my employer?",
        "What is a mini-job?",
        "How does the tax return work for employees?",
    ]),
    ("Health", ":material/favorite:", [
        "Do I need health insurance in Germany?",
        "How do I find a family doctor (Hausarzt)?",
        "Where can I find a doctor who speaks English?",
        "How do I get a sick note for work?",
        "Which pharmacy is open at night or on Sunday?",
        "How do I find a dentist?",
        "What does public health insurance cover?",
        "How do I see a specialist?",
        "I am pregnant. What should I do first?",
        "How do I get my child vaccinated?",
    ]),
    ("Legal & police", ":material/gavel:", [
        "My landlord wants to keep my whole deposit. What can I do?",
        "How do I report a stolen bike to the police?",
        "My landlord wants to raise my rent. Is that allowed?",
        "I got a fine (Bußgeld). What should I do?",
        "Where can I get free legal advice?",
        "My neighbours are very loud at night. What can I do?",
        "I received a letter from a debt collector. What now?",
        "How do I cancel a contract, like my phone or gym?",
        "I was scammed online. Where do I report it?",
        "Can my landlord enter my flat without asking?",
    ]),
    ("Lost something", ":material/search:", [
        "I lost my passport and fly home in 10 days. What do I do?",
        "I lost my wallet. What should I do first?",
        "I lost my residence permit card. What now?",
        "How do I block my lost bank card?",
        "Where is the lost and found office (Fundbüro)?",
        "I left something on the train. How do I get it back?",
        "I lost my health insurance card. What should I do?",
        "My phone was stolen. What should I do?",
        "I lost my driving licence. How do I get a new one?",
        "I lost my keys and cannot get into my flat. What can I do?",
    ]),
]

st.set_page_config(page_title="ClearPath", page_icon="🧭")

# ---------------- Styles (fonts, colours, cards) ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@400;500;600&display=swap');
.stApp {font-family: 'Inter', sans-serif;}
h1, h2, h3 {font-family: 'Manrope', sans-serif !important;}
.cp-top {display: flex; align-items: center; gap: 10px;}
.cp-logo {width: 42px; height: 42px; border-radius: 12px; background: #1B4F9C;
  display: flex; align-items: center; justify-content: center;}
.cp-brand {font-family: 'Manrope', sans-serif; font-weight: 800; font-size: 26px; color: #172033;}
.cp-h1 {font-family: 'Manrope', sans-serif; font-weight: 800; font-size: 30px; line-height: 1.2;
  color: #172033; margin: 18px 0 4px;}
.cp-sub {color: #4F586A; font-size: 15px; margin: 0 0 12px;}
.cp-hero {display: flex; align-items: center; gap: 16px; background: linear-gradient(135deg, #1B4F9C, #6D28D9); border-radius: 22px;
  padding: 18px 20px; color: #FFFFFF; margin: 8px 0 6px;}
.cp-mic {width: 64px; height: 64px; border-radius: 50%; background: #F2A541;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;}
.cp-hero b {font-family: 'Manrope', sans-serif; font-size: 18px;}
.cp-hero span {display: block; font-size: 13px; color: #D5E1F5; margin-top: 4px; line-height: 1.4;}
button[kind="secondary"] {background: #FFFFFF !important; border: 1px solid #E4E0D6 !important;
  border-radius: 16px !important; min-height: 60px; font-weight: 600 !important; color: #172033 !important;}
button[kind="secondary"]:hover {border-color: #1B4F9C !important; color: #1B4F9C !important;}
button[kind="primary"] {border-radius: 12px !important; font-weight: 600 !important; min-height: 46px;}
.stTabs [data-baseweb="tab"] {font-weight: 600;}
.cp-sos a {display: block; background: #DC2626; color: #FFFFFF !important; text-decoration: none;
  padding: 10px 14px; border-radius: 10px; margin-bottom: 8px; font-weight: 600;}
.cp-sos a.light {background: #FBE3DF; color: #A32314 !important;}
.cp-step {background: #F5F3EE; border-left: 4px solid #1B4F9C; padding: 8px 12px;
  border-radius: 8px; margin-bottom: 8px; font-size: 0.9rem;}
/* Tabs as coloured pill buttons (works with old and new Streamlit versions) */
.stTabs [role="tablist"] {gap: 8px; flex-wrap: wrap; border-bottom: none !important; box-shadow: none !important;}
.stTabs [role="tab"] {border-radius: 999px !important; padding: 8px 16px !important; height: auto !important;
  border: 2px solid transparent !important; margin: 0 !important;}
.stTabs [role="tab"] p {font-weight: 700 !important;}
.stTabs [role="tab"]:nth-of-type(1) {background: #E1ECFB !important; border-color: #B9CDEE !important;}
.stTabs [role="tab"]:nth-of-type(2) {background: #FDEBD3 !important; border-color: #F5C98E !important;}
.stTabs [role="tab"]:nth-of-type(3) {background: #DDF3EF !important; border-color: #A6DDD3 !important;}
.stTabs [role="tab"]:nth-of-type(4) {background: #EDE7FB !important; border-color: #CDBDF3 !important;}
.stTabs [role="tab"]:nth-of-type(1) p {color: #1B4F9C !important;}
.stTabs [role="tab"]:nth-of-type(2) p {color: #9A3412 !important;}
.stTabs [role="tab"]:nth-of-type(3) p {color: #0F766E !important;}
.stTabs [role="tab"]:nth-of-type(4) p {color: #5B21B6 !important;}
.stTabs [role="tab"]:nth-of-type(1)[aria-selected="true"] {background: #1B4F9C !important; border-color: #1B4F9C !important;}
.stTabs [role="tab"]:nth-of-type(2)[aria-selected="true"] {background: #C2410C !important; border-color: #C2410C !important;}
.stTabs [role="tab"]:nth-of-type(3)[aria-selected="true"] {background: #0F766E !important; border-color: #0F766E !important;}
.stTabs [role="tab"]:nth-of-type(4)[aria-selected="true"] {background: #6D28D9 !important; border-color: #6D28D9 !important;}
.stTabs [role="tab"][aria-selected="true"] p {color: #FFFFFF !important;}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"],
.stTabs [data-testid="stTabHighlight"], .stTabs [data-testid="stTabBorder"] {display: none !important;}
/* Topic tiles: each tile its own colour (targets the tile by its key) */
.st-key-topic_0 button {background: #EDE7FB !important; border: 2px solid #CDBDF3 !important; color: #5B21B6 !important;}
.st-key-topic_1 button {background: #E1ECFB !important; border: 2px solid #B9CDEE !important; color: #1B4F9C !important;}
.st-key-topic_2 button {background: #FDEBD3 !important; border: 2px solid #F5C98E !important; color: #9A3412 !important;}
.st-key-topic_3 button {background: #FCE7F3 !important; border: 2px solid #F5B8D8 !important; color: #9D174D !important;}
.st-key-topic_4 button {background: #DDF3EF !important; border: 2px solid #A6DDD3 !important; color: #0F766E !important;}
.st-key-topic_5 button {background: #E3F4EA !important; border: 2px solid #A7DDBC !important; color: #15803D !important;}
.st-key-topic_0 button p, .st-key-topic_1 button p, .st-key-topic_2 button p,
.st-key-topic_3 button p, .st-key-topic_4 button p, .st-key-topic_5 button p {color: inherit !important; font-weight: 700;}
.st-key-topic_0 button:hover, .st-key-topic_1 button:hover, .st-key-topic_2 button:hover,
.st-key-topic_3 button:hover, .st-key-topic_4 button:hover, .st-key-topic_5 button:hover {filter: brightness(0.96); transform: translateY(-1px);}
/* Sidebar steps: one colour each */
.cp-step:nth-of-type(1) {border-left-color: #1B4F9C; background: #E1ECFB;}
.cp-step:nth-of-type(2) {border-left-color: #C2410C; background: #FDEBD3;}
.cp-step:nth-of-type(3) {border-left-color: #0F766E; background: #DDF3EF;}
.cp-step:nth-of-type(4) {border-left-color: #6D28D9; background: #EDE7FB;}
/* Stage banners: a colour per stage */
.cp-stage.c0 {background: #1B4F9C;}
.cp-stage.c1 {background: #0F766E;}
.cp-stage.c2 {background: #C2410C;}
.cp-stage.c3 {background: #6D28D9;}
.cp-stage.c4 {background: #15803D;}
.cp-stage.c5 {background: #BE185D;}
.cp-stage.c6 {background: #0369A1;}
.cp-stage.c7 {background: #A16207;}
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] {display: none;}
/* Answer: badge, card, source chips */
.cp-badge {display: inline-block; padding: 6px 14px; border-radius: 999px; font-weight: 700;
  font-size: 14px; margin: 12px 0 8px;}
.cp-badge.routine {background: #E3F4EA; color: #14532D;}
.cp-badge.urgent {background: #FDEBD3; color: #7A3E00;}
.cp-badge.complex {background: #E1ECFB; color: #123A75;}
.cp-badge.emergency {background: #FBE3DF; color: #A32314;}
.cp-answer {background: #FFFFFF; border-radius: 16px; padding: 18px 20px; border-left: 6px solid #1B4F9C;
  box-shadow: 0 1px 4px rgba(23,32,51,0.08); line-height: 1.6; color: #172033;}
.cp-answer.routine {border-left-color: #16A34A;}
.cp-answer.urgent {border-left-color: #EA8C00;}
.cp-answer.complex {border-left-color: #1B4F9C;}
.cp-answer.emergency {border-left-color: #DC2626; background: #FFF5F3;}
.cp-answer a {color: #1B4F9C;}
.cp-sources {margin: 12px 0 4px;}
.cp-sources b {font-size: 13px; color: #4F586A; margin-right: 6px;}
.cp-sources a {display: inline-block; background: #FFFFFF; border: 1px solid #C9D6EA; color: #1B4F9C !important;
  border-radius: 999px; padding: 6px 12px; margin: 4px 6px 0 0; font-size: 13px; font-weight: 600; text-decoration: none;}
.cp-sources a:hover {background: #E1ECFB;}
/* Just arrived: stage banners */
.cp-stage {background: #1B4F9C; color: #FFFFFF; border-radius: 16px; padding: 12px 18px; margin: 24px 0 10px;
  display: flex; justify-content: space-between; align-items: center; gap: 10px;
  font-family: 'Manrope', sans-serif; font-weight: 800; font-size: 18px;}
.cp-stage span {font-family: 'Inter', sans-serif; font-weight: 600; font-size: 13px; white-space: nowrap;
  background: rgba(255,255,255,0.18); padding: 4px 10px; border-radius: 999px;}
/* Letter: status ticket */
.cp-ticket {border-radius: 18px; padding: 16px 20px; margin: 12px 0; display: flex; align-items: center; gap: 14px;}
.cp-ticket .icon {font-size: 30px;}
.cp-ticket b {font-family: 'Manrope', sans-serif; font-size: 20px; display: block;}
.cp-ticket small {font-size: 14px;}
.cp-ticket.red {background: #FBE3DF; color: #7F1D1D; border: 2px solid #F3B4AB;}
.cp-ticket.orange {background: #FDEBD3; color: #7A3E00; border: 2px solid #F5C98E;}
.cp-ticket.green {background: #E3F4EA; color: #14532D; border: 2px solid #A7DDBC;}
</style>
""", unsafe_allow_html=True)

# ---------------- Sidebar ----------------
with st.sidebar:
    st.markdown("### 🚨 Emergency")
    st.markdown("""
<div class="cp-sos">
<a href="tel:112">🚑 112 · Ambulance / Fire</a>
<a href="tel:110">👮 110 · Police</a>
<a class="light" href="tel:116117">🩺 116 117 · On-call doctor</a>
<a class="light" href="tel:08001110111">💬 0800 111 0 111 · TelefonSeelsorge</a>
</div>
""", unsafe_allow_html=True)

    st.markdown("### 🧭 How ClearPath works")
    st.markdown("""
<div class="cp-step">💬 <b>Ask</b> by text or voice, in 12 languages</div>
<div class="cp-step">🔎 <b>Sort</b>: routine, urgent, complex or emergency</div>
<div class="cp-step">📋 <b>Steps</b> from official sources</div>
<div class="cp-step">👤 <b>Human help</b> for complex cases</div>
""", unsafe_allow_html=True)

    st.divider()
    st.caption("🔒 No account. No stored questions, voice or letters.")
    st.caption("ClearPath gives general information, not legal advice. Demo version, Ironhack capstone project.")

# ---------------- Header ----------------
st.markdown("""
<div class="cp-top">
<div class="cp-logo"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/></svg></div>
<div class="cp-brand">ClearPath</div>
</div>
<div class="cp-h1">How can I help you today?</div>
<p class="cp-sub">Any everyday problem in Germany. Clear steps from official sources.</p>
""", unsafe_allow_html=True)

language = st.selectbox("🌍 Your language", LANGUAGES)
st.caption("Answers are created by AI. Please check important details.")

tab_ask, tab_letter, tab_near, tab_arrival = st.tabs(
    ["💬 Ask a question", "📬 Scan a letter", "📍 Near me", "✈️ Just arrived"]
)


URL_PATTERN = re.compile(r"https?://[^\s<>()]+")
BADGES = {
    "routine": "✅ Routine · here are your steps",
    "urgent": "⏰ Urgent · act today",
    "complex": "👤 Complex · a ClearPath consultant can help",
    "emergency": "🚨 Emergency · call 112 now",
}


def link_html(match):
    url = match.group(0)
    clean = url.rstrip(".,;:")
    return f'<a href="{clean}" target="_blank">{clean}</a>{url[len(clean):]}'


def show_answer(text, category):
    """Answer as a coloured card with clickable source chips. AI text is escaped, so no HTML can be injected."""
    links = list(dict.fromkeys(url.rstrip(".,;:") for url in URL_PATTERN.findall(text)))
    body = html.escape(text)
    body = URL_PATTERN.sub(link_html, body)
    body = body.replace("\n", "<br>")
    chips = ""
    if links:
        chips = '<div class="cp-sources"><b>Official sources:</b>' + "".join(
            f'<a href="{url}" target="_blank">🔗 {url.split("//")[1].split("/")[0].replace("www.", "")}</a>'
            for url in links) + "</div>"
    st.markdown(f'<div class="cp-badge {category}">{BADGES.get(category, BADGES["complex"])}</div>'
                f'<div class="cp-answer {category}">{body}</div>{chips}', unsafe_allow_html=True)


def show_ticket(colour, icon, title, text):
    st.markdown(f'<div class="cp-ticket {colour}"><div class="icon">{icon}</div>'
                f'<div><b>{html.escape(title)}</b><small>{html.escape(text)}</small></div></div>',
                unsafe_allow_html=True)


def use_example(examples):
    # Pick a random example, but not the one that is already in the box
    current = st.session_state.get("question", "")
    choices = [q for q in examples if q != current]
    st.session_state["question"] = random.choice(choices)


# ---------------- Tab 1: Ask a question ----------------
with tab_ask:
    st.markdown("""
<div class="cp-hero">
<div class="cp-mic"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="#172033" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0"/><path d="M12 18v3"/></svg></div>
<div><b>Tap and speak</b><span>Any problem, in your language. Use the microphone below, or type your question.</span></div>
</div>
""", unsafe_allow_html=True)

    audio = st.audio_input("🎤 Speak your question")
    question = st.text_area(
        "Or type your question",
        key="question",
        placeholder="e.g. I lost my passport and fly home in 10 days. What do I do?",
    )

    st.markdown("**Popular topics** · tap one to try an example")
    columns = st.columns(3)
    for number, (label, icon, examples) in enumerate(TOPICS):
        columns[number % 3].button(label, icon=icon, key=f"topic_{number}",
                                   on_click=use_example, args=(examples,),
                                   use_container_width=True)

    read_aloud = st.checkbox("🔊 Read the answer out loud")

    if st.button("Get my answer", type="primary", use_container_width=True):
        result = None
        try:
            if audio is not None:
                with st.spinner("Listening..."):
                    question = speech_to_text(audio)
                st.write(f"**You asked:** {question}")

            if len(question.strip()) < 5:
                st.warning("Please type or say your problem in a few words.")
            else:
                with st.spinner("Finding the official steps..."):
                    result = clearpath_graph.invoke({"question": question, "language": language})
        except Exception:
            st.error("Sorry, ClearPath can't answer right now. Please try again in a minute. In an emergency, call 112.")

        if result:
            category = result["category"]
            answer = result["final_answer"]
            show_answer(answer, category)

            if read_aloud:
                try:
                    with st.spinner("Preparing the audio..."):
                        st.audio(text_to_speech(answer, language), format="audio/mp3")
                except Exception as e:
                    print("AUDIO ERROR:", e)
                    st.info("The audio is not available right now, but you can read the answer above.")

# ---------------- Tab 2: Scan a letter ----------------
with tab_letter:
    st.write("Upload a photo of an official letter. ClearPath tells you what it is and what to do.")
    st.caption("Tip: cover your name, address and ID numbers before uploading. The letter is not stored.")
    letter = st.file_uploader("Photo of your letter", type=["jpg", "jpeg", "png"])

    if letter is not None:
        st.image(letter, width=300)
        if st.button("Explain my letter", type="primary", use_container_width=True):
            info = None
            try:
                with st.spinner("Reading your letter..."):
                    info = explain_letter(letter, language)
            except Exception:
                st.error("Sorry, ClearPath can't read the letter right now. Please try again in a minute.")

            if info:
                if info.get("letter_type") == "unreadable":
                    st.warning("I couldn't read this letter. Please upload a clear, straight photo.")
                else:
                    status = info.get("status")
                    if status == "DEADLINE":
                        show_ticket("orange", "🟠", f"Deadline: {info.get('deadline')}", "Act before this date. See the next steps below.")
                    elif status == "ACTION_NEEDED":
                        show_ticket("red", "🔴", "Action needed", "You need to do something. See the next steps below.")
                    else:
                        show_ticket("green", "🟢", "Just keep", "No action needed. Keep the letter in a safe place.")

                    with st.container(border=True):
                        st.write(f"**What it is:** {info.get('letter_type')}")
                        st.write(f"**From:** {info.get('sender')}")
                        st.write(info.get("summary"))
                        st.write("**Next steps:**")
                        for number, step in enumerate(info.get("next_steps", []), start=1):
                            st.write(f"{number}. {step}")
                    st.caption("ClearPath gives general information, not legal advice.")

# ---------------- Tab 3: Near me ----------------
with tab_near:
    st.write("Find important places near you: doctors, pharmacies, schools, Kitas and more.")
    st.caption("Only the postcode or city you type is used. No GPS, nothing is stored.")

    place = st.text_input("Your postcode or city", placeholder="e.g. 10115 or Berlin Mitte")
    place_type = st.selectbox("What are you looking for?", list(PLACE_TYPES.keys()))

    if st.button("Find places near me", type="primary", use_container_width=True):
        if len(place.strip()) < 3:
            st.warning("Please type a postcode or a city.")
        else:
            try:
                with st.spinner("Searching the map..."):
                    location = find_location(place)
                    places = None
                    if location:
                        places = find_places(location[0], location[1], PLACE_TYPES[place_type])

                if location is None:
                    st.warning("I couldn't find this place in Germany. Please check the postcode or city.")
                elif places.empty:
                    st.info("No places of this type found within 2 km. Try a bigger city or another postcode.")
                else:
                    st.success(f"Found {len(places)} places within 2 km")
                    st.dataframe(places[["name", "address", "distance (km)"]], hide_index=True)
                    st.map(places, latitude="lat", longitude="lon")
            except Exception as e:
                print("MAP ERROR:", e)
                st.error("The map service is busy right now. Please try again in a minute. In an emergency, call 112.")

    st.caption("Map data © OpenStreetMap contributors")

# ---------------- Tab 4: Just arrived ----------------
@st.cache_data(ttl=3600, show_spinner=False)
def nearest_offices(city, word):
    location = find_location(city)
    if not location:
        return None
    return find_places(location[0], location[1], word)


def show_offices(city, word, label):
    try:
        offices = nearest_offices(city, word)
        if offices is not None and not offices.empty:
            st.markdown(f"**📍 {label} in {city}**")
            table = offices[["name", "address", "distance (km)"]].head(3)
            st.dataframe(table.rename(columns={"distance (km)": "km from city centre"}), hide_index=True)
        else:
            st.info(f"Search for \"{word} {city}\" on your city's website to find the right office.")
    except Exception as e:
        print("OFFICE SEARCH ERROR:", e)
        st.info(f"Search for \"{word} {city}\" on your city's website to find the right office.")


with tab_arrival:
    st.write("Tell us about your stay. ClearPath makes your personal checklist, so you know what to do and how to stay legal in Germany.")
    purpose = st.selectbox("🎯 Why are you in Germany?", PURPOSES)
    citizenship = st.selectbox("🌍 Your citizenship", CITIZENSHIPS)
    settle = purpose.startswith("🏡")

    where = NEW_HERE
    path = None
    joining = None
    years = None
    if settle:
        where = st.radio("🏠 Are you already living in Germany?", [NEW_HERE, LIVE_HERE], horizontal=True)
        if where == LIVE_HERE:
            years = st.radio("📅 How long have you lived in Germany?", YEARS, horizontal=True)
        if citizenship != EU:
            label = "🪪 Your current residence permit" if where == LIVE_HERE else "🪪 Your visa (how you will come)"
            path = st.selectbox(label, PATHS)
            if path == "Family reunification":
                joining = st.selectbox("💞 Who are you joining in Germany?", JOINING)

    col1, col2 = st.columns(2)
    family = col1.selectbox("👨‍👩‍👧 Who is with you?", FAMILIES)
    airport = "Other airport"
    if where == NEW_HERE:
        airport = col2.selectbox("✈️ Arrival airport", list(AIRPORTS.keys()))

    city_label = "🏙️ City you live in" if where == LIVE_HERE else "🏙️ City you are going to"
    city_choice = st.selectbox(city_label, CITIES)
    if city_choice == "Other":
        city = st.text_input("Type your city", placeholder="e.g. Paderborn").strip()
    else:
        city = clean_city(city_choice)

    st.caption("Your answers are only used to build the list on this screen. Nothing is stored. "
               "Only the city is sent to OpenStreetMap to find the nearest offices.")

    if st.button("Show my checklist", type="primary", use_container_width=True):
        st.session_state["arrival_ready"] = True

    if st.session_state.get("arrival_ready"):
        sections = build_checklist(purpose, citizenship, family, airport, city, path, where, joining, years)
        total = sum(len(steps) for _, steps in sections)
        progress_slot = st.empty()
        done = 0
        needs_permit = citizenship != EU and not purpose.startswith("🧳")

        for section_number, (heading, steps) in enumerate(sections):
            count = f"{len(steps)} step" + ("" if len(steps) == 1 else "s")
            st.markdown(f'<div class="cp-stage c{section_number % 8}">{heading}<span>{count}</span></div>', unsafe_allow_html=True)
            for number, item in enumerate(steps):
                with st.container(border=True):
                    if st.checkbox(f"**{item['title']}**", key=f"arrival_{section_number}_{number}_{item['title']}"):
                        done += 1
                    st.write(item["detail"])
                    st.caption(f"Official source: {item['source']}")
            if heading.startswith("🏠 First 2 weeks") and city:
                show_offices(city, "Bürgeramt", "Bürgeramt (registration office)")
            if heading.startswith("🛂") and city and needs_permit:
                show_offices(city, "Ausländerbehörde", "Ausländerbehörde (immigration office)")

        progress_slot.progress(done / total if total else 0, text=f"{done} of {total} steps done")
        st.caption("This checklist gives general information from official sources, not legal advice. "
                   "Rules can change: always check with the office named in each step. Your ticks are not stored.")
