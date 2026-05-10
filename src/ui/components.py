import streamlit as st

def show_header(title, subtitle=""):
    st.markdown(f"""
    <div style="background-color: #1e1e2e; border-left: 4px solid #6c63ff; padding: 20px; margin-bottom: 20px; border-radius: 4px;">
        <h1 style="color: white; font-size: 28px; margin: 0; padding: 0;">{title}</h1>
        <p style="color: #a0a0b0; font-size: 14px; margin: 5px 0 0 0; padding: 0;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

def show_metric_card(label, value, color="#6c63ff"):
    st.markdown(f"""
    <div style="background-color: #1e1e2e; border-top: 4px solid {color}; padding: 15px; border-radius: 8px; text-align: center;">
        <h2 style="color: white; font-size: 32px; font-weight: bold; margin: 0;">{value}</h2>
        <p style="color: #a0a0b0; font-size: 14px; margin: 5px 0 0 0;">{label}</p>
    </div>
    """, unsafe_allow_html=True)

def show_progress_bar(current, total, label="Progress"):
    if total > 0:
        progress = min(current / total, 1.0)
    else:
        progress = 0.0
    st.progress(progress)
    st.caption(f"{label}: {current} of {total}")

def show_alert(message, type="info"):
    colors = {
        "info": "#6c63ff",      # purple
        "success": "#00d4aa",   # teal
        "warning": "#ffa500",   # orange
        "error": "#ff6b6b"      # coral
    }
    icons = {
        "info": "ℹ️",
        "success": "✅",
        "warning": "⚠️",
        "error": "❌"
    }
    color = colors.get(type, colors["info"])
    icon = icons.get(type, icons["info"])
    
    st.markdown(f"""
    <div style="background-color: #1e1e2e; border-left: 4px solid {color}; padding: 15px; margin-bottom: 15px; border-radius: 4px;">
        <span style="color: white; font-size: 16px;">{icon} {message}</span>
    </div>
    """, unsafe_allow_html=True)
