from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.date import DateTrigger
from datetime import datetime, timedelta
import pytz
from src.notifications.email_sender import send_email, APP_URL

try:
    from src.config.settings import DEMO_MODE
except Exception:
    DEMO_MODE = True

PAKISTAN_TZ = pytz.timezone("Asia/Karachi")

_scheduler = BackgroundScheduler()
_scheduler.start()

def _body_day1(student_name, gap_concept, subject, topic) -> str:
    return f"""Dear {student_name},

Your quiz results are in! Our AI identified your exact learning gap:

GAP IDENTIFIED: {gap_concept}
Subject: {subject} — Topic: {topic}

TODAY IS DAY 1 OF YOUR 3-DAY STUDY PLAN.

What to do today:
1. Open your study plan: {APP_URL}
2. Read today's explanation carefully
3. Complete today's 3 practice exercises
4. Watch the recommended YouTube video

Time needed: 25 minutes
Your re-quiz is in 3 days.

EduPath AI Team"""

def _body_day2(student_name, gap_concept, subject, topic) -> str:
    return f"""Dear {student_name},

Day 2! You are halfway through your plan.

FOCUS: {gap_concept}

What to do today:
1. Open EduPath AI: {APP_URL}
2. Review yesterday's explanation (5 minutes)
3. Complete Day 2 exercises
4. Rewatch the YouTube video if needed

Time needed: 20 minutes
Your re-quiz is TOMORROW. Keep going!

Students who complete Day 2 score 40% higher.

EduPath AI Team"""

def _body_day3(student_name, gap_concept, subject, topic) -> str:
    return f"""Dear {student_name},

FINAL DAY before your re-quiz tomorrow!

CONCEPT TO MASTER: {gap_concept}

What to do today:
1. Open EduPath AI: {APP_URL}
2. Review ALL 3 days of explanations
3. Complete Day 3 exercises
4. Watch the YouTube video one final time
5. Get a good night's sleep

Time needed: 30 minutes
YOUR RE-QUIZ IS TOMORROW AT 9AM.

EduPath AI Team"""

def _body_quiz_day(student_name, gap_concept, subject, topic) -> str:
    return f"""Dear {student_name},

TODAY IS RE-QUIZ DAY!

You have studied for 3 days and learned:
{gap_concept}

OPEN YOUR RE-QUIZ NOW: {APP_URL}

Click: I'm Ready — Start Re-Quiz

After finishing you will see:
- Before vs after score graph
- Your personal improvement percentage
- Progress report sent to your parent

We believe in you!
EduPath AI Team"""

def _send_with_parent(to_email, parent_email, subject, body) -> bool:
    result = send_email(to_email, subject, body)
    if parent_email and parent_email.strip():
        send_email(parent_email, f"[Parent Update] {subject}", body)
    return result

def send_day1_morning(student_email, student_name, gap_concept, subject, topic, parent_email=None) -> bool:
    subj = "EduPath AI — Day 1: Your Study Plan!"
    body = _body_day1(student_name, gap_concept, subject, topic)
    return _send_with_parent(student_email, parent_email, subj, body)

def send_day2_morning(student_email, student_name, gap_concept, subject, topic, parent_email=None) -> bool:
    subj = "EduPath AI — Day 2: Keep Going!"
    body = _body_day2(student_name, gap_concept, subject, topic)
    return _send_with_parent(student_email, parent_email, subj, body)

def send_day3_morning(student_email, student_name, gap_concept, subject, topic, parent_email=None) -> bool:
    subj = "EduPath AI — Day 3: Final Day!"
    body = _body_day3(student_name, gap_concept, subject, topic)
    return _send_with_parent(student_email, parent_email, subj, body)

def send_quiz_day(student_email, student_name, gap_concept, subject, topic, parent_email=None) -> bool:
    subj = "EduPath AI — TODAY IS RE-QUIZ DAY!"
    body = _body_quiz_day(student_name, gap_concept, subject, topic)
    return _send_with_parent(student_email, parent_email, subj, body)

def schedule_notifications(student_email, student_name, gap_concept, subject, topic, parent_email=None):
    now = datetime.now(PAKISTAN_TZ)

    day1_time = now + timedelta(days=1)
    day1_time = day1_time.replace(hour=8, minute=0, second=0)

    day2_time = now + timedelta(days=2)
    day2_time = day2_time.replace(hour=8, minute=0, second=0)

    day3_time = now + timedelta(days=3)
    day3_time = day3_time.replace(hour=8, minute=0, second=0)

    quiz_time = now + timedelta(days=4)
    quiz_time = quiz_time.replace(hour=9, minute=0, second=0)

    safe_email = student_email.replace("@", "_").replace(".", "_")

    _scheduler.add_job(
        func=send_day1_morning,
        trigger=DateTrigger(run_date=day1_time),
        args=[student_email, student_name, gap_concept, subject, topic, parent_email],
        id=f"day1_{safe_email}",
        replace_existing=True
    )

    _scheduler.add_job(
        func=send_day2_morning,
        trigger=DateTrigger(run_date=day2_time),
        args=[student_email, student_name, gap_concept, subject, topic, parent_email],
        id=f"day2_{safe_email}",
        replace_existing=True
    )

    _scheduler.add_job(
        func=send_day3_morning,
        trigger=DateTrigger(run_date=day3_time),
        args=[student_email, student_name, gap_concept, subject, topic, parent_email],
        id=f"day3_{safe_email}",
        replace_existing=True
    )

    _scheduler.add_job(
        func=send_quiz_day,
        trigger=DateTrigger(run_date=quiz_time),
        args=[student_email, student_name, gap_concept, subject, topic, parent_email],
        id=f"quiz_{safe_email}",
        replace_existing=True
    )

    return {
        "day1": day1_time.strftime("%B %d at 8:00 AM"),
        "day2": day2_time.strftime("%B %d at 8:00 AM"),
        "day3": day3_time.strftime("%B %d at 8:00 AM"),
        "quiz": quiz_time.strftime("%B %d at 9:00 AM")
    }

def get_scheduled_jobs(student_email) -> list:
    safe_email = student_email.replace("@", "_").replace(".", "_")
    jobs = []
    for job_id in [f"day1_{safe_email}", f"day2_{safe_email}", f"day3_{safe_email}", f"quiz_{safe_email}"]:
        job = _scheduler.get_job(job_id)
        if job:
            jobs.append({
                "id": job_id,
                "next_run": str(job.next_run_time)
            })
    return jobs
