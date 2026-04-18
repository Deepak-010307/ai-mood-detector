import streamlit as st
from textblob import TextBlob

# Page setup
st.set_page_config(page_title="AI Mood Detector", page_icon="🧠")

# Title
st.title("🧠 AI Mood Detector")
st.write("Type something and I’ll detect your mood!")

# Input box
text = st.text_area("Enter your text here:")

# Mood detection function
def detect_mood(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0.2:
        return "Happy 😊", polarity
    elif polarity < -0.2:
        return "Sad 😢", polarity
    else:
        return "Neutral 😐", polarity

# Button click
if st.button("Analyze Mood"):
    if text.strip() == "":
        st.warning("Please enter some text!")
    else:
        mood, score = detect_mood(text)

        st.success(f"Detected Mood: {mood}")
        
        # Confidence bar
        st.write("Confidence Level:")
        st.progress(min(abs(score), 1.0))