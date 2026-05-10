import streamlit as st
from src.ui.components import show_header, show_metric_card, show_alert
from src.notifications.email_sender import send_email

def student_page():
    topic = st.session_state.get("topic", "Unknown")
    subject = st.session_state.get("subject", "Unknown")
    
    show_header("👤 Student Registration", f"Quiz: {topic} — {subject}")
    
    col1, col2 = st.columns(2)
    with col1:
        show_metric_card("Subject", subject, color="#6c63ff")
    with col2:
        show_metric_card("Topic", topic, color="#00d4aa")
        
    st.write("---")
    
    with st.container():
        st.markdown("<h3 style='color: white;'>Please enter your details to begin</h3>", unsafe_allow_html=True)
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        parent_email = st.text_input("Parent Email (Optional)")
        
        if st.button("Begin Quiz →", use_container_width=True):
            if not name:
                show_alert("Please enter your Full Name.", type="error")
            elif "@" not in email or "." not in email:
                show_alert("Please enter a valid Email Address.", type="error")
            else:
                st.session_state["student_name"] = name
                st.session_state["student_email"] = email
                st.session_state["parent_email"] = parent_email
                
                # Send confirmation email
                subject_line = "Welcome to EduPath AI!"
                body = f"Hi {name},\n\nYou have successfully registered for the {topic} quiz in {subject}. Good luck!\n\nBest,\nEduPath AI"
                send_email(email, subject_line, body)
                if parent_email and "@" in parent_email and "." in parent_email:
                    send_email(parent_email, subject_line, body)
                
                st.session_state["stage"] = "quiz"
                st.rerun()
                
    st.markdown("""
    <div style="background-color: #1e1e2e; padding: 20px; border-radius: 8px; margin-top: 30px; text-align: center; border-left: 4px solid #00d4aa;">
        <h4 style="color: white; font-style: italic; margin: 0;">"The beautiful thing about learning is that no one can take it away from you."</h4>
        <p style="color: #a0a0b0; margin-top: 10px; margin-bottom: 0;">— B.B. King</p>
    </div>
    """, unsafe_allow_html=True)
