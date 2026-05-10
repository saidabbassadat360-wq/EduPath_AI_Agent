import streamlit as st
import atexit

try:
    from src.notifications.scheduler import _scheduler
    atexit.register(lambda: _scheduler.shutdown(wait=False))
except Exception:
    pass

from src.ui.teacher_page import teacher_page
from src.ui.student_page import student_page
from src.ui.quiz_page import quiz_page
from src.ui.plan_page import plan_page
from src.ui.results_page import results_page
from src.ui.dashboard_page import dashboard_page

st.set_page_config(
  page_title="EduPath AI 2.0",
  page_icon="🎓",
  layout="wide"
)

try:
    from src.config.settings import DEMO_MODE
except Exception:
    DEMO_MODE = True

if DEMO_MODE:
    st.markdown(
        '<div style="background-color: #ffd93d; color: #333; padding: 10px; border-radius: 8px; text-align: center; margin-bottom: 15px;">'
        '⚠️ Demo Mode Active — Running without API keys. All AI features are simulated.'
        '</div>',
        unsafe_allow_html=True
    )

if "_initialized" not in st.session_state:
    st.session_state.clear()
    st.session_state._initialized = True
    st.session_state.stage = "teacher"
    st.session_state.student_name = ""
    st.session_state.student_email = ""
    st.session_state.parent_email = ""
    st.session_state.subject = ""
    st.session_state.topic = ""
    st.session_state.grade = "Grade 8"
    st.session_state.quiz_questions = []
    st.session_state.quiz_answers = []
    st.session_state.gap_concept = None
    st.session_state.study_plan = None
    st.session_state.pre_score = None
    st.session_state.post_score = None
    st.session_state.error = None
    st.session_state.re_quiz = False
    st.session_state.engine = None
    st.session_state.question_index = 0
    st.session_state.notifications_scheduled = False
    st.session_state.schedule_times = {}

defaults = {
    "stage": "teacher",
    "student_name": "",
    "student_email": "",
    "parent_email": "",
    "subject": "",
    "topic": "",
    "grade": "Grade 8",
    "quiz_questions": [],
    "quiz_answers": [],
    "gap_concept": None,
    "study_plan": None,
    "pre_score": None,
    "post_score": None,
    "error": None,
    "re_quiz": False,
    "engine": None,
    "question_index": 0,
    "notifications_scheduled": False,
    "schedule_times": {}
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

try:
    stage = st.session_state.stage
    if stage == "teacher":
        teacher_page()
    elif stage == "student":
        student_page()
    elif stage == "quiz":
        quiz_page()
    elif stage == "plan":
        plan_page()
    elif stage == "results":
        results_page()
    elif stage == "dashboard":
        dashboard_page()
except Exception as e:
    st.error(f"Something went wrong: {e}")
    if st.button("🔄 Reset App"):
        st.session_state.clear()
        st.rerun()
