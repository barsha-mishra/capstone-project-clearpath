import streamlit as st
from graph import clearpath_graph
from voice import speech_to_text, text_to_speech
from letter import explain_letter

LANGUAGES = [
    "English", "German", "Hindi", "Ukrainian", "Turkish", "Arabic", "Polish",
    "Romanian", "French", "Spanish", "Chinese (Mandarin)", "Japanese",
]

st.set_page_config(page_title="ClearPath", page_icon="🧭")

st.title("🧭 ClearPath")
st.write("Clear steps for everyday life in Germany, from official sources.")
st.caption("Answers are created by AI. Please check important details. "
           "ClearPath does not store your questions, your voice or your letters.")

language = st.selectbox("Your language", LANGUAGES)

tab_ask, tab_letter = st.tabs(["💬 Ask a question", "📬 Scan a letter"])

# ---------------- Tab 1: Ask a question ----------------
with tab_ask:
    question = st.text_area(
        "Type your question",
        placeholder="e.g. I lost my passport and fly home in 10 days. What do I do?",
    )
    audio = st.audio_input("🎤 Or speak your question")
    read_aloud = st.checkbox("🔊 Read the answer out loud")

    if st.button("Get my answer", type="primary"):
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
            st.error("Sorry, ClearPath can't answer right now. Please try again in a minute. "
                     "In an emergency, call 112.")

        if result:
            category = result["category"]
            answer = result["final_answer"]
            if category == "emergency":
                st.error(answer)
            elif category == "urgent":
                st.warning("⏰ Urgent – act today")
                st.write(answer)
            elif category == "complex":
                st.info("👤 A ClearPath consultant can help with this case.")
                st.write(answer)
            else:
                st.success("✅ Here are your steps")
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
    st.caption("Tip: cover your name, address and ID numbers before uploading. "
               "The letter is not stored.")
    letter = st.file_uploader("Photo of your letter", type=["jpg", "jpeg", "png"])

    if letter is not None:
        st.image(letter, width=300)
        if st.button("Explain my letter", type="primary"):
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

                    st.write(f"**What it is:** {info.get('letter_type')}")
                    st.write(f"**From:** {info.get('sender')}")
                    st.write(info.get("summary"))
                    st.write("**Next steps:**")
                    for number, step in enumerate(info.get("next_steps", []), start=1):
                        st.write(f"{number}. {step}")
                    st.caption("ClearPath gives general information, not legal advice.")