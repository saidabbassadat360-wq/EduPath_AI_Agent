import openai
from src.config.settings import OPENAI_API_KEY, DEMO_MODE
from src.notifications.email_sender import send_email

if not DEMO_MODE:
    client = openai.OpenAI(api_key=OPENAI_API_KEY)

def generate_motivation_message(pre_score, post_score, student_name, gap_concept) -> str:
    improvement = post_score - pre_score
    
    if DEMO_MODE:
        if improvement >= 70:
            return "AMAZING! In just 3 days you went from struggling to mastering this concept. You proved that the gap can be fixed. Now let us find the next one!"
        if improvement >= 40:
            return "Great progress! 3 days ago you were stuck. Today you scored significantly higher. That is what focused effort looks like."
        if improvement >= 10:
            return "You are moving in the right direction. The gap is closing. Let us extend the plan by 2 more days and you will get there completely."
        return "That is okay. Sometimes the gap is deeper than one layer. EduPath found a new specific block — let us target that one next."

    system_prompt = "You are a supportive and encouraging tutor."
    user_prompt = (
        f"Student: {student_name}. Gap concept: {gap_concept}.\n"
        f"Pre-quiz score: {pre_score}%. Post-quiz score: {post_score}%.\n"
        f"Improvement: {improvement}%.\n"
        f"Write a short (3-4 sentence) personalized motivational message based on their result.\n"
        f"Use these tiers:\n"
        f"- 70%+ improvement: celebrate mastery\n"
        f"- 40-69%: great progress, one more round\n"
        f"- 10-39%: closing the gap, extend by 2 days\n"
        f"- below 10% or negative: found a deeper block, name the new target"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return "You did a great job working on this concept. Let's keep moving forward!"

def send_progress_report(student_email, parent_email, student_name, gap_concept, pre_score, post_score, motivation_message) -> bool:
    improvement = post_score - pre_score
    
    subject = f"EduPath AI — Progress Report for {student_name}"
    
    body = (
        f"Progress Report for {student_name}\n"
        f"-----------------------------------------\n"
        f"Gap Concept Studied: {gap_concept}\n\n"
        f"Pre-Quiz Score: {pre_score}%\n"
        f"Post-Quiz Score: {post_score}%\n"
        f"Improvement: {improvement}%\n\n"
        f"Teacher's Note:\n{motivation_message}\n\n"
        f"-----------------------------------------\n"
        f"Best,\nEduPath AI"
    )
    
    student_success = send_email(student_email, subject, body)
    if parent_email:
        send_email(parent_email, subject, body)
        
    return student_success
