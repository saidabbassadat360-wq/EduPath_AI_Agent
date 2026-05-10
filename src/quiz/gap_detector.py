import openai
from src.config.settings import OPENAI_API_KEY, DEMO_MODE

if not DEMO_MODE:
    client = openai.OpenAI(api_key=OPENAI_API_KEY)

def detect_gap(subject, topic, quiz_history) -> str:
    if DEMO_MODE:
        return "Understanding why denominators must match before adding or subtracting fractions"
        
    system_prompt = "You are an expert tutor."
    
    history_text = ""
    for item in quiz_history:
        history_text += f"Question: {item.get('question')}\n"
        history_text += f"Student answered: {item.get('selected')}\n"
        history_text += f"Correct answer: {item.get('correct')}\n"
        history_text += f"Was correct: {item.get('was_correct')}\n\n"

    user_prompt = (
        f"Here is a student's quiz history on {topic} in {subject}:\n\n"
        f"{history_text}\n"
        f"Identify the single most specific concept the student is missing. "
        f"Be very precise — not just \"fractions\" but \"why denominators must match before adding fractions\". "
        f"Respond with only the concept name, nothing else."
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
        return "Unable to detect gap"
