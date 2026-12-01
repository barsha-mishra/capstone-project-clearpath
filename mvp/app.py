import streamlit as st
from graph import clearpath_graph
from voice import speech_to_text, text_to_speech

LANGUAGES = [
    "English", "German", "Hindi", "Ukrainian", "Turkish", "Arabic", "Polish",
    "Romanian", "French", "Spanish", "Chinese (Mandarin)", "Japanese",
]

st.set_page_config(page_title="ClearPath", page_icon="🧭")

st.title("🧭 ClearPath")
st.write("Clear steps for everyday life in Germany, from official sources.")
st.caption("Answers are created by AI. Please check important details. "
           "ClearPath does not store your question or your voice.")

language = st.selectbox("Your language", LANGUAGES)
question = st.text_area(
    "Type your question",
    placeholder="e.g. I lost my passport and fly home in 10 days. What do I do?",
)
audio = st.audio_input("🎤 Or speak your question")
read_aloud = st.checkbox("🔊 Read the answer out loud")

if st.button("Get my answer", type="primary"):
    try:
        # 1. If the user spoke, turn the voice into text
        if audio is not None:
            with st.spinner("Listening..."):
                question = speech_to_text(audio)
            st.write(f"**You asked:** {question}")

        # 2. Check the question
        if len(question.strip()) < 5:
            st.warning("Please type or say your problem in a few words.")
            st.stop()

        # 3. Get the answer from the LangGraph brain
        with st.spinner("Finding the official steps..."):
            result = clearpath_graph.invoke({"question": question, "language": language})

    except Exception:
        st.error("Sorry, ClearPath can't answer right now. Please try again in a minute. "
                 "In an emergency, call 112.")
        st.stop()

    # 4. Show the answer in the right colour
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

    # 5. Read the answer out loud (optional)
    if read_aloud:
        try:
            with st.spinner("Preparing the audio..."):
                st.audio(text_to_speech(answer, language), format="audio/mp3")
        except Exception as e:
            print("AUDIO ERROR:", e)
            st.info("The audio is not available right now, but you can read the answer above.")