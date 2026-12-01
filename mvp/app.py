import streamlit as st
from graph import clearpath_graph
from voice import speech_to_text, text_to_speech
from letter import explain_letter
from nearby import PLACE_TYPES, find_location, find_places
from arrival import ARRIVAL_STEPS

LANGUAGES = [
    "English", "German", "Hindi", "Ukrainian", "Turkish", "Arabic", "Polish",
    "Romanian", "French", "Spanish", "Chinese (Mandarin)", "Japanese",
]

# Topic tiles: label, icon, example question
TOPICS = [
    ("Just arrived", ":material/flight_land:", "I just arrived in Germany. What do I need to do first?"),
    ("Documents", ":material/badge:", "I moved to a new flat. Do I need to register?"),
    ("Work", ":material/work:", "I just found out my job ends next month. What should I do?"),
    ("Health", ":material/favorite:", "Do I need health insurance in Germany?"),
    ("Legal & police", ":material/gavel:", "My landlord wants to keep my whole deposit. What can I do?"),
    ("Lost something", ":material/search:", "I lost my passport and fly home in 10 days. What do I do?"),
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
.cp-hero {display: flex; align-items: center; gap: 16px; background: #1B4F9C; border-radius: 22px;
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


def use_example(text):
    st.session_state["question"] = text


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
    for number, (label, icon, example) in enumerate(TOPICS):
        columns[number % 3].button(label, icon=icon, key=f"topic_{number}",
                                   on_click=use_example, args=(example,),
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
            if category == "emergency":
                st.error(answer)
            else:
                if category == "urgent":
                    st.warning("⏰ Urgent – act today")
                elif category == "complex":
                    st.info("👤 A ClearPath consultant can help with this case.")
                else:
                    st.success("✅ Here are your steps")
                with st.container(border=True):
                    st.write(answer)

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
                        st.warning(f"🟠 Deadline: {info.get('deadline')}")
                    elif status == "ACTION_NEEDED":
                        st.error("🔴 Action needed")
                    else:
                        st.success("🟢 Just keep – no action needed")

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
with tab_arrival:
    st.write("Your first weeks in Germany, step by step. Tick what you have already done.")
    progress_slot = st.empty()

    done = 0
    current_phase = None
    for number, step in enumerate(ARRIVAL_STEPS):
        if step["phase"] != current_phase:
            current_phase = step["phase"]
            st.subheader(current_phase)
        with st.container(border=True):
            if st.checkbox(f"**{step['title']}**", key=f"arrival_{number}"):
                done += 1
            st.write(step["detail"])
            st.caption(f"Official source: {step['source']}")

    progress_slot.progress(done / len(ARRIVAL_STEPS), text=f"{done} of {len(ARRIVAL_STEPS)} steps done")
    st.caption("This checklist is the same for everyone and checked against official sources. Your ticks are not stored.")