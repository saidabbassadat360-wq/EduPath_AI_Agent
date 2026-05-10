from src.memory.session_store import get_all_sessions, clear_session, save_session
from src.notifications.scheduler import send_day1_morning
from src.ui.components import show_header, show_metric_card, show_alert
from src.config.settings import DEMO_MODE
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

def dashboard_page():
    if DEMO_MODE and not get_all_sessions():
        save_session("demo@student.com", {
            "student_name": "Demo Student",
            "student_email": "demo@student.com",
            "parent_email": "",
            "subject": "Mathematics",
            "topic": "Fractions",
            "gap_concept": "Understanding why denominators must match before adding fractions",
            "pre_score": 35,
            "post_score": 78,
            "stage": "results"
        })
        show_alert("Demo Mode: Showing sample student data", "info")

    show_header("📊 Teacher Dashboard", "Real-Time Class Overview")

    sessions = get_all_sessions()

    if not sessions:
        show_alert("No students have taken the quiz yet. Share the app link to get started!", "info")
        if st.button("← Back to Setup"):
            st.session_state.stage = "teacher"
            st.rerun()
        return

    data = []
    for email, s in sessions.items():
        student_name = s.get("student_name", "Unknown")
        student_email = email
        gap_concept = s.get("gap_concept")
        pre_score = s.get("pre_score")
        post_score = s.get("post_score")
        
        improvement = None
        if pre_score is not None and post_score is not None:
            improvement = post_score - pre_score
            
        if post_score is not None:
            status = "✅ Complete"
        elif gap_concept is not None and post_score is None:
            status = "📚 Studying"
        else:
            status = "🧠 In Quiz"
            
        data.append({
            "Name": student_name,
            "Email": student_email,
            "Gap Concept": gap_concept,
            "Pre Score": pre_score,
            "Post Score": post_score,
            "Improvement": improvement,
            "Status": status,
            "_subject": s.get("subject", ""),
            "_topic": s.get("topic", ""),
            "_parent_email": s.get("parent_email", None)
        })

    col1, col2, col3, col4 = st.columns(4)
    total_students = len(sessions)
    
    valid_pre = [d["Pre Score"] for d in data if d["Pre Score"] is not None]
    avg_pre = sum(valid_pre) / len(valid_pre) if valid_pre else "N/A"
    
    valid_post = [d["Post Score"] for d in data if d["Post Score"] is not None]
    avg_post = sum(valid_post) / len(valid_post) if valid_post else "N/A"
    
    valid_imp = [d["Improvement"] for d in data if d["Improvement"] is not None]
    avg_imp = sum(valid_imp) / len(valid_imp) if valid_imp else "N/A"

    with col1:
        show_metric_card("Total Students", total_students)
    with col2:
        val = f"{avg_pre:.1f}%" if isinstance(avg_pre, float) else avg_pre
        show_metric_card("Avg Pre Score", val)
    with col3:
        val = f"{avg_post:.1f}%" if isinstance(avg_post, float) else avg_post
        show_metric_card("Avg Post Score", val)
    with col4:
        if isinstance(avg_imp, float):
            imp_color = "#00d4aa" if avg_imp >= 0 else "#ff6b6b"
            imp_sign = "+" if avg_imp >= 0 else ""
            show_metric_card("Avg Improvement", f"{imp_sign}{avg_imp:.1f}%", imp_color)
        else:
            show_metric_card("Avg Improvement", avg_imp)

    df = pd.DataFrame(data)
    display_df = df.drop(columns=["_subject", "_topic", "_parent_email"])
    
    st.subheader("👥 Student Progress")
    st.dataframe(display_df, use_container_width=True)

    st.subheader("🧩 Most Common Knowledge Gaps")
    gaps = [d["Gap Concept"] for d in data if d["Gap Concept"] is not None]
    if gaps:
        from collections import Counter
        gap_counts = Counter(gaps)
        
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(10, max(3, len(gap_counts))))
        ax.barh(list(gap_counts.keys()), list(gap_counts.values()), color="#6c63ff")
        ax.set_title("Knowledge Gaps Across All Students")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()
    else:
        st.info("No gap data yet.")

    st.write("---")
    
    bcol1, bcol2, bcol3 = st.columns(3)
    
    with bcol1:
        if st.button("📧 Remind All Students", use_container_width=True):
            for d in data:
                if d["Email"] and d["Gap Concept"]:
                    send_day1_morning(
                        d["Email"], 
                        d["Name"], 
                        d["Gap Concept"],
                        d["_subject"], 
                        d["_topic"], 
                        d["_parent_email"]
                    )
            show_alert("Reminders sent to all students!", "success")
            
    with bcol2:
        if st.button("🗑️ Clear All Sessions", use_container_width=True):
            for email in list(sessions.keys()):
                clear_session(email)
            show_alert("All sessions cleared.", "info")
            st.rerun()
            
    with bcol3:
        if st.button("← Back to Setup", use_container_width=True):
            st.session_state.stage = "teacher"
            st.rerun()
