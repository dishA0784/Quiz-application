import streamlit as st
import random
import time
import os

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Quiz App",
    page_icon="🧠",
    layout="centered"
)

HIGH_SCORES_FILE = "high_scores.txt"
TIME_LIMIT = 10  # seconds per question

# ---------------- QUESTIONS ----------------
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["Paris", "London", "Berlin", "Madrid"],
        "answer": "Paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "answer": "Mars"
    },
    {
        "question": "What is 2 + 2?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"],
        "answer": "William Shakespeare"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "answer": "Pacific"
    }
]

# ---------------- HIGH SCORE FUNCTIONS ----------------
def load_high_scores():
    if not os.path.exists(HIGH_SCORES_FILE):
        return []
    with open(HIGH_SCORES_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_score(score):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    with open(HIGH_SCORES_FILE, "a") as f:
        f.write(f"{score},{timestamp}\n")

# ---------------- SESSION STATE INIT ----------------
if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False
    st.session_state.q_index = 0
    st.session_state.score = 0
    st.session_state.start_time = time.time()
    random.shuffle(questions)

# ---------------- UI ----------------
st.markdown(
    "<h1 style='text-align:center;'>🧠 Interactive Quiz App</h1>",
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- START SCREEN ----------------
if not st.session_state.quiz_started:
    st.info("⏱️ You have **10 seconds** for each question.")
    if st.button("🚀 Start Quiz"):
        st.session_state.quiz_started = True
        st.session_state.start_time = time.time()
        st.rerun()

# ---------------- QUIZ SCREEN ----------------
elif st.session_state.q_index < len(questions):

    q = questions[st.session_state.q_index]

    elapsed = time.time() - st.session_state.start_time
    remaining = max(0, int(TIME_LIMIT - elapsed))

    st.progress(remaining / TIME_LIMIT)
    st.write(f"⏳ **Time Left:** `{remaining} seconds`")

    st.markdown(f"### ❓ Question {st.session_state.q_index + 1}")
    st.markdown(f"**{q['question']}**")

    answer = st.radio(
        "Choose your answer:",
        q["options"],
        key=f"radio_{st.session_state.q_index}"
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("✅ Submit"):
            if answer == q["answer"]:
                st.success("Correct! 🎉")
                st.session_state.score += 1
            else:
                st.error(f"Wrong ❌ Correct answer: **{q['answer']}**")

            time.sleep(1)
            st.session_state.q_index += 1
            st.session_state.start_time = time.time()
            st.rerun()

    with col2:
        if remaining == 0:
            st.warning(f"⏰ Time's up! Correct answer: **{q['answer']}**")
            time.sleep(1)
            st.session_state.q_index += 1
            st.session_state.start_time = time.time()
            st.rerun()

# ---------------- RESULT SCREEN ----------------
else:
    percentage = (st.session_state.score / len(questions)) * 100
    save_score(st.session_state.score)

    st.success("🎉 Quiz Completed!")
    st.markdown(f"""
    ### 📊 Your Results
    - **Score:** {st.session_state.score}/{len(questions)}
    - **Percentage:** {percentage:.1f}%
    """)

    st.markdown("---")
    st.markdown("### 🏆 High Scores")

    scores = load_high_scores()
    if scores:
        for i, s in enumerate(scores[-5:][::-1], 1):
            score, time_stamp = s.split(",", 1)
            st.write(f"**{i}.** {score} points — {time_stamp}")
    else:
        st.info("No high scores yet!")

    if st.button("🔁 Restart Quiz"):
        st.session_state.clear()
        st.rerun()
