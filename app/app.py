import streamlit as st
from graph import clearpath_graph

LANGUAGES = [
    "English", "German", "Hindi", "Ukrainian", "Turkish", "Arabic", "Polish",
    "Romanian", "French", "Spanish", "Chinese (Mandarin)", "Japanese",
]

st.set_page_config(page_title="ClearPath", page_icon="🧭")

st.title("🧭 ClearPath")
st.write("Clear steps for everyday life in Germany, from official sources.")
st.caption("Answers are created by AI. Please check important details. "
           "ClearPath does not store your question.")

language = st.selectbox("Your language", LANGUAGES)
question = st.text_area(
    "Your question",
    placeholder="e.g. I lost my passport and fly home in 10 days. What do I do?",
)

if st.button("Get my answer", type="primary"):
    if len(question.strip()) < 5:
        st.warning("Please describe your problem in a few words.")
    else:
        with st.spinner("Finding the official steps..."):
            result = clearpath_graph.invoke({"question": question, "language": language})

        category = result["category"]
        if category == "emergency":
            st.error(result["final_answer"])
        elif category == "urgent":
            st.warning("⏰ Urgent – act today")
            st.write(result["final_answer"])
        elif category == "complex":
            st.info("👤 A ClearPath consultant can help with this case.")
            st.write(result["final_answer"])
        else:
            st.success("✅ Here are your steps")
            st.write(result["final_answer"])