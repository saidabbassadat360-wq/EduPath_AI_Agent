import streamlit as st
from src.ui.components import show_header, show_metric_card
from src.results.graph_generator import create_score_graph
from src.results.progress_report import generate_motivation_message, send_progress_report

def results_page():
    show_header("🏆 Your Results", "Before vs After Comparison")
    
    pre_score = st.session_state.get("pre_score", 0)
    post_score = st.session_state.get("post_score", 85) # fallback if none
    student_name = st.session_state.get("student_name", "Student")
    gap_concept = st.session_state.get("gap_concept", "Unknown")
    student_email = st.session_state.get("student_email", "")
    parent_email = st.session_state.get("parent_email", None)
    
    improvement = post_score - pre_score
    
    col1, col2, col3 = st.columns(3)
    with col1:
        show_metric_card("Pre Score", f"{pre_score}%", "#6c63ff")
    with col2:
        show_metric_card("Post Score", f"{post_score}%", "#00d4aa")
    with col3:
        imp_color = "#00d4aa" if improvement >= 0 else "#ff6b6b"
        imp_sign = "+" if improvement >= 0 else ""
        show_metric_card("Improvement", f"{imp_sign}{improvement}%", imp_color)
        
    if improvement >= 40:
        st.markdown(f"""
        <div style="background-color: #00d4aa33; border: 1px solid #00d4aa; padding: 15px; border-radius: 8px; text-align: center; margin-top: 20px;">
            <h2 style="color: #00d4aa; margin: 0;">🎉 Outstanding! You mastered it! 🎉</h2>
        </div>
        """, unsafe_allow_html=True)
        
    if "motivation" not in st.session_state:
        with st.spinner("Generating teacher's feedback..."):
            st.session_state.motivation = generate_motivation_message(pre_score, post_score, student_name, gap_concept)
            
    st.markdown(f"""
    <div style="background-color: #1e1e2e; padding: 25px; border-radius: 8px; margin-top: 30px; border-left: 4px solid #6c63ff;">
        <h3 style="color: white; margin-top: 0;">Teacher's Note</h3>
        <p style="color: #d0d0d0; font-size: 16px; font-style: italic;">"{st.session_state.motivation}"</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("---")
    
    img_bytes = create_score_graph(pre_score, post_score, student_name)
    st.image(img_bytes, use_column_width=True)
    
    st.write("---")
    
    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        if st.button("📤 Send Report to Parent", use_container_width=True):
            res = send_progress_report(student_email, parent_email, student_name, gap_concept, pre_score, post_score, st.session_state.motivation)
            if res:
                st.success("Report sent successfully!")
            else:
                st.error("Failed to send report.")
    with btn_col2:
        if st.button("🔄 Start New Session", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.session_state["stage"] = "teacher"
            st.rerun()
