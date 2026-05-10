from src.notifications.scheduler import (
  schedule_notifications, get_scheduled_jobs,
  send_day1_morning, send_day2_morning,
  send_day3_morning, send_quiz_day)
from src.planner.study_plan import generate_plan
from src.ui.components import (show_header,
  show_alert, show_metric_card)
import streamlit as st

def plan_page():
    pre_score = st.session_state.get("pre_score")
    gap_concept = st.session_state.get("gap_concept")
    subject = st.session_state.get("subject", "")
    topic = st.session_state.get("topic", "")
    student_name = st.session_state.get("student_name", "Student")
    student_email = st.session_state.get("student_email", "")
    parent_email = st.session_state.get("parent_email", "")

    if pre_score is None or gap_concept is None or not subject or not topic:
        st.error("No quiz data found.")
        st.info("Please complete the quiz first.")
        if st.button("Go to Start"):
            st.session_state.clear()
            st.rerun()
        return

    show_header("📚 Your Personal Study Plan", "3 Days to Close the Gap")

    show_alert(f"Gap Identified: {gap_concept}", "warning")

    if not st.session_state.get("study_plan"):
        with st.spinner("Building your plan..."):
            plan = generate_plan(subject, topic, gap_concept)
            st.session_state.study_plan = plan
            
    plan = st.session_state.study_plan

    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<div style='background-color: #1e1e2e; padding: 15px; border-radius: 8px; border-top: 4px solid #6c63ff; height: 100%;'>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #6c63ff; margin-top: 0;'>📅 Day 1</h3>", unsafe_allow_html=True)
        st.write(plan["day1"]["explanation"])
        for idx, ex in enumerate(plan["day1"]["exercises"], 1):
            st.write(f"{idx}. {ex}")
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div style='background-color: #1e1e2e; padding: 15px; border-radius: 8px; border-top: 4px solid #00d4aa; height: 100%;'>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #00d4aa; margin-top: 0;'>📅 Day 2</h3>", unsafe_allow_html=True)
        st.write(plan["day2"]["explanation"])
        for idx, ex in enumerate(plan["day2"]["exercises"], 1):
            st.write(f"{idx}. {ex}")
        st.markdown("</div>", unsafe_allow_html=True)

    with col3:
        st.markdown("<div style='background-color: #1e1e2e; padding: 15px; border-radius: 8px; border-top: 4px solid #ff6b6b; height: 100%;'>", unsafe_allow_html=True)
        st.markdown("<h3 style='color: #ff6b6b; margin-top: 0;'>📅 Day 3</h3>", unsafe_allow_html=True)
        st.write(plan["day3"]["explanation"])
        for idx, ex in enumerate(plan["day3"]["exercises"], 1):
            st.write(f"{idx}. {ex}")
        st.markdown("</div>", unsafe_allow_html=True)

    video = plan.get("video", {})
    if video and video.get("url"):
        st.markdown("### 🎥 Recommended Video")
        st.markdown(f"""
        <div style='background-color: #1e1e2e; padding: 20px; border-radius: 8px;'>
            <h4 style='color: white; margin-top: 0;'>{video.get('title', 'Video Tutorial')}</h4>
            <a href='{video['url']}' target='_blank' style='display: inline-block; background-color: #ff0000; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold;'>▶ Watch Now on YouTube</a>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 📬 Email Notifications")
    
    if not st.session_state.get("notifications_scheduled"):
        st.info("""
        📅 Click below to activate your 4-day email schedule. Emails will be sent automatically:
        • Day 1 tomorrow at 8:00 AM
        • Day 2 in 2 days at 8:00 AM  
        • Day 3 in 3 days at 8:00 AM
        • Re-Quiz alert in 4 days at 9:00 AM
        You do NOT need to click again after this.
        """)

        if st.button("🚀 Activate Automatic Email Schedule", type="primary"):
            if student_email:
                schedule = schedule_notifications(
                    student_email, student_name,
                    gap_concept, subject, topic,
                    parent_email if parent_email else None
                )
                st.session_state.notifications_scheduled = True
                st.session_state.schedule_times = schedule
                show_alert(
                    "✅ Done! Emails scheduled automatically:"
                    f"\n📧 Day 1: {schedule['day1']}"
                    f"\n📧 Day 2: {schedule['day2']}"
                    f"\n📧 Day 3: {schedule['day3']}"
                    f"\n🎯 Quiz Day: {schedule['quiz']}",
                    "success"
                )
                st.rerun()
            else:
                show_alert("No email found. Go back to student page and enter your email.", "error")
    else:
        schedule = st.session_state.get("schedule_times", {})
        show_alert(
            "✅ Notifications Active! Sending:"
            f"\n📧 Day 1: {schedule.get('day1','')}"
            f"\n📧 Day 2: {schedule.get('day2','')}"
            f"\n📧 Day 3: {schedule.get('day3','')}"
            f"\n🎯 Quiz: {schedule.get('quiz','')}",
            "success"
        )

    st.markdown("### 📧 Send Now (Manual)")
    st.caption("Use these to test or send immediately")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📧 Day 1 Now"):
            ok = send_day1_morning(student_email, student_name, gap_concept, subject, topic, parent_email or None)
            if ok: show_alert("Day 1 sent!","success")
            else: show_alert("Failed","error")
        st.caption("Today's study plan")

    with col2:
        if st.button("📧 Day 2 Now"):
            ok = send_day2_morning(student_email, student_name, gap_concept, subject, topic, parent_email or None)
            if ok: show_alert("Day 2 sent!","success")
            else: show_alert("Failed","error")
        st.caption("Keep going reminder")

    with col3:
        if st.button("📧 Day 3 Now"):
            ok = send_day3_morning(student_email, student_name, gap_concept, subject, topic, parent_email or None)
            if ok: show_alert("Day 3 sent!","success")
            else: show_alert("Failed","error")
        st.caption("Final day warning")

    with col4:
        if st.button("🎯 Quiz Day Now"):
            ok = send_quiz_day(student_email, student_name, gap_concept, subject, topic, parent_email or None)
            if ok: show_alert("Quiz alert sent!","success")
            else: show_alert("Failed","error")
        st.caption("Come back for re-quiz!")

    st.markdown("---")
    if st.button("✅ I'm Ready — Start Re-Quiz", type="primary"):
        st.session_state.re_quiz = True
        st.session_state.engine = None
        st.session_state.quiz_questions = []
        st.session_state.question_index = 0
        st.session_state.stage = "quiz"
        st.rerun()
