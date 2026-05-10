import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

try:
    from src.config.settings import GMAIL_SENDER, GMAIL_APP_PASSWORD, DEMO_MODE
except Exception:
    DEMO_MODE = True
    GMAIL_SENDER = ""
    GMAIL_APP_PASSWORD = ""

APP_URL = "http://localhost:8501"

def send_email(to_email, subject, body) -> bool:
    if DEMO_MODE or not GMAIL_SENDER:
        print("=" * 50)
        print(f"[DEMO EMAIL] To: {to_email}")
        print(f"Subject: {subject}")
        print(f"Body preview: {body[:200]}...")
        print("=" * 50)
        return True

    try:
        message = MIMEMultipart()
        message["From"] = GMAIL_SENDER
        message["To"] = to_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))
        
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
            server.login(GMAIL_SENDER, GMAIL_APP_PASSWORD)
            server.sendmail(GMAIL_SENDER, to_email, message.as_string())
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False
