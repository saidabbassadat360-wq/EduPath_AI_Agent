from src.quiz.adaptive_engine import AdaptiveEngine
from src.quiz.question_generator import generate_questions
from src.quiz.gap_detector import detect_gap
from src.ui.components import (show_header, 
  show_progress_bar, show_alert, show_metric_card)
from src.config.settings import DEMO_MODE
import streamlit as st
import time

def quiz_page():
    # SAFETY CHECK 1 — subject and topic must exist
    subject = st.session_state.get("subject", "")
    topic = st.session_state.get("topic", "")
    student_name = st.session_state.get("student_name", "Student")

    if not subject or not topic:
        st.error("❌ No subject or topic found.")
        st.info("Please start from the beginning.")
        if st.button("🏠 Go to Start"):
            st.session_state.clear()
            st.rerun()
        return

    show_header("🧠 Adaptive Quiz", f"Topic: {topic} — {subject}")

    # SAFETY CHECK 2 — re-quiz badge
    if st.session_state.get("re_quiz", False):
        st.markdown("""<div style='background:#ff6b6b; color:white; padding:10px; border-radius:8px; text-align:center; font-weight:bold; margin-bottom:15px;'>
        🔄 Re-Quiz Mode — Prove Your Improvement!
        </div>""", unsafe_allow_html=True)

    # SAFETY CHECK 3 — initialize engine
    if st.session_state.get("engine") is None:
        st.session_state.engine = AdaptiveEngine(subject, topic)
    engine = st.session_state.engine

    # SAFETY CHECK 4 — load questions safely
    if not st.session_state.get("quiz_questions"):
        with st.spinner("Loading questions..."):
            questions = []
            try:
                questions = engine.get_next_questions(3)
            except:
                questions = []
            if not questions:
                try:
                    questions = generate_questions(subject, topic, "medium", 3)
                except:
                    questions = []
            if not questions:
                st.error("Could not load questions.")
                st.info("Check your OpenAI API key in .env")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("🔄 Retry"):
                        st.session_state.engine = None
                        st.session_state.quiz_questions = []
                        st.rerun()
                with col2:
                    if st.button("🏠 Go to Start"):
                        st.session_state.clear()
                        st.rerun()
                return
            st.session_state.quiz_questions = questions
            st.session_state.question_index = 0

    # SAFETY CHECK 5 — question_index
    if "question_index" not in st.session_state:
        st.session_state.question_index = 0

    quiz_questions = st.session_state.quiz_questions
    question_index = st.session_state.question_index

    if question_index >= len(quiz_questions):
        with st.spinner("Loading next questions..."):
            new_qs = []
            try:
                new_qs = engine.get_next_questions(3)
            except:
                new_qs = []
            if not new_qs:
                try:
                    new_qs = generate_questions(subject, topic, engine.difficulty, 3)
                except:
                    new_qs = []
            if new_qs:
                st.session_state.quiz_questions = new_qs
                st.session_state.question_index = 0
                quiz_questions = new_qs
                question_index = 0
            else:
                st.warning("Loading next questions...")
                if st.button("🔄 Retry"):
                    st.session_state.question_index = 0
                    st.rerun()
                return

    # SHOW PROGRESS
    total_answered = len(engine.history)
    show_progress_bar(total_answered, 10, "Quiz Progress")

    col1, col2, col3 = st.columns(3)
    with col1:
        show_metric_card("Answered", total_answered)
    with col2:
        correct = sum(1 for h in engine.history if h.get("was_correct", False))
        show_metric_card("Correct", correct)
    with col3:
        show_metric_card("Difficulty", engine.difficulty.upper())

    # CHECK IF QUIZ COMPLETE
    if total_answered >= 10:
        with st.spinner("🔍 Analysing answers..."):
            score = engine.get_score()
            if st.session_state.get("re_quiz", False):
                st.session_state.post_score = score["percentage"]
                st.session_state.re_quiz = False
                st.session_state.engine = None
                st.session_state.quiz_questions = []
                st.session_state.question_index = 0
                st.session_state.stage = "results"
                st.rerun()
            else:
                st.session_state.pre_score = score["percentage"]
                try:
                    gap = detect_gap(subject, topic, engine.history)
                except:
                    gap = f"Core concepts in {topic}"
                st.session_state.gap_concept = gap
                st.session_state.engine = None
                st.session_state.quiz_questions = []
                st.session_state.question_index = 0
                st.session_state.stage = "plan"
                st.rerun()
        return

    # DISPLAY QUESTION
    current_q = quiz_questions[question_index]

    question_text = current_q.get("question", "Question not available")
    options = current_q.get("options", {
        "A": "Option A", "B": "Option B",
        "C": "Option C", "D": "Option D"
    })

    st.markdown(f"""
    <div style='background:#1e1e2e; padding:24px;
    border-radius:12px; 
    border-left:4px solid #6c63ff;
    margin:20px 0;'>
    <p style='color:white; font-size:20px;
    font-weight:bold; margin:0;'>
    Q{total_answered + 1}. {question_text}
    </p></div>""", unsafe_allow_html=True)

    choices = [f"{k}: {v}" for k, v in options.items()]

    selected = st.radio(
        "Choose your answer:",
        choices,
        key=f"radio_{total_answered}_{question_index}",
        index=None
    )

    if st.button("Submit Answer →", key=f"submit_{total_answered}_{question_index}", disabled=selected is None):
        selected_letter = selected[0] if selected else "A"
        correct_answer = current_q.get("answer", "A")
        was_correct = engine.record_answer(
            question_text,
            selected_letter,
            correct_answer
        )
        if was_correct:
            show_alert("✅ Correct! Well done.", "success")
        else:
            correct_text = options.get(correct_answer, "")
            show_alert(
                f"❌ Incorrect. Correct answer: "
                f"{correct_answer} — {correct_text}",
                "error"
            )
            
        time.sleep(1.5)
        
        st.session_state.question_index += 1
        new_idx = st.session_state.question_index
        if new_idx >= len(st.session_state.quiz_questions):
            new_qs = []
            try:
                new_qs = engine.get_next_questions(3)
            except:
                new_qs = []
            if not new_qs:
                try:
                    new_qs = generate_questions(
                        subject, topic, 
                        engine.difficulty, 3)
                except:
                    new_qs = []
            if new_qs:
                st.session_state.quiz_questions = new_qs
                st.session_state.question_index = 0
        st.rerun()
