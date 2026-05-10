import streamlit as st
from src.ui.components import show_header

def teacher_page():
    col_hdr1, col_hdr2 = st.columns([8, 2])
    with col_hdr1:
        show_header("🎓 EduPath AI 2.0", "Personalized Learning Gap Detector")
    with col_hdr2:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📊 View Dashboard", use_container_width=True):
            st.session_state["stage"] = "dashboard"
            st.rerun()
    
    col1, col2 = st.columns([4, 6])
    
    with col1:
        st.markdown("""
        <div style="background-color: #1e1e2e; padding: 20px; border-radius: 8px;">
            <h3 style="color: #6c63ff; margin-top: 0;">Teacher Instructions</h3>
            <p style="color: #d0d0d0;">Welcome to EduPath AI!</p>
            <ol style="color: #d0d0d0;">
                <li>Enter the <b>Subject</b> you are teaching.</li>
                <li>Enter the specific <b>Topic</b> you want to test.</li>
                <li>Select the appropriate <b>Grade</b> level.</li>
                <li>Launch the session and hand over to the student!</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        subject = st.text_input("Subject", placeholder="e.g. Mathematics, Physics, Urdu")
        topic = st.text_input("Topic", placeholder="e.g. Fractions, Newton's Laws, Parts of Speech")
        grade = st.selectbox("Grade Level", ["Grade 6", "Grade 7", "Grade 8", "Grade 9", "Grade 10"])
        
        if st.button("🚀 Launch Quiz Session", use_container_width=True):
            if subject and topic:
                st.session_state["subject"] = subject
                st.session_state["topic"] = topic
                st.session_state["grade"] = grade
                st.session_state["stage"] = "student"
                st.rerun()
            else:
                st.error("Please enter both Subject and Topic.")
                
        if subject or topic:
            st.markdown(f"""
            <div style="margin-top: 20px; padding: 15px; background-color: #1e1e2e; border-radius: 8px; border: 1px solid #6c63ff;">
                <p style="color: #00d4aa; margin: 0; text-align: center;">Quiz will cover: <b>{topic or '...'}</b> in <b>{subject or '...'}</b> for <b>{grade}</b></p>
            </div>
            """, unsafe_allow_html=True)
