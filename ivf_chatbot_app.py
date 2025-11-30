# -*- coding: utf-8 -*-
"""
Created on Tue Nov 25 06:48:04 2025

@author: SUPRIYA ANANTHU
"""

import json
import difflib
import streamlit as st
import speech_recognition as sr


# -----------------------
# LOAD IVF DATASET
# -----------------------
DATASET_PATH = "ivf_chatbot_dataset_1000.json"

with open(DATASET_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

questions = [q["question"] for q in data]
answers = [q["answer"] for q in data]


# -----------------------
# SIMPLE SEARCH FUNCTION
# -----------------------
def get_best_answer(user_query):
    matches = difflib.get_close_matches(user_query.lower(), questions, n=1, cutoff=0.4)

    if matches:
        best_q = matches[0]
        idx = questions.index(best_q)
        return answers[idx]
    else:
        return "I’m sorry, I don’t have information about that. Please ask another IVF-related question."


# -----------------------
# VOICE INPUT FUNCTION
# -----------------------
def record_voice():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎤 Listening… speak now")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        return text
    except:
        return ""


# -----------------------
# STREAMLIT UI
# -----------------------
st.title("🤖 IVF Assistant Chatbot")

st.write("### Ask your question (text OR voice)")

col1, col2 = st.columns([3, 1])

with col1:
    user_text = st.text_input("Enter your question here:")

with col2:
    if st.button("🎤 Speak"):
        voice_text = record_voice()
        if voice_text:
            user_text = voice_text
            st.success(f"🗣 You said: **{user_text}**")
        else:
            st.error("Sorry, I couldn't understand your voice. Try again.")

# ANSWER
if st.button("Get Answer"):
    if user_text.strip():
        response = get_best_answer(user_text)
        st.write("### 🤖 Answer:")
        st.write(response)
    else:
        st.warning("Please type or speak a question!")

