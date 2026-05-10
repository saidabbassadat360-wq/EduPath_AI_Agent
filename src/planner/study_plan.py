import json
import openai
from src.config.settings import OPENAI_API_KEY, DEMO_MODE
from src.planner.youtube_finder import find_video

if not DEMO_MODE:
    client = openai.OpenAI(api_key=OPENAI_API_KEY)

def generate_plan(subject, topic, gap_concept) -> dict:
    if DEMO_MODE:
        video = find_video(gap_concept)
        return {
            "day1": {
                "explanation": "When adding fractions, the denominators must be the same. Think of it like slices of pizza — you can only add slices that are the same size. To make them the same size, find the Lowest Common Denominator (LCD).",
                "exercises": [
                    "Find the LCD of 1/3 and 1/4",
                    "Convert 1/3 into an equivalent fraction with denominator 12",
                    "Add 1/3 + 1/4 using the LCD method"
                ]
            },
            "day2": {
                "explanation": "Now practice finding equivalent fractions. Multiply both the numerator and denominator by the same number. This does not change the value — only the appearance.",
                "exercises": [
                    "Write 3 equivalent fractions for 1/2",
                    "Convert 2/3 to a fraction with denominator 9",
                    "Are 4/6 and 2/3 equivalent? Show your working"
                ]
            },
            "day3": {
                "explanation": "Today we put it all together. Practise adding and subtracting fractions with different denominators. Always find the LCD first, convert both fractions, then operate on numerators only.",
                "exercises": [
                    "Solve: 1/4 + 2/3",
                    "Solve: 3/5 - 1/3",
                    "Create your own fraction addition problem and solve it"
                ]
            },
            "video": video
        }
        
    system_prompt = "You are an expert teacher."
    
    user_prompt = (
        f"A student is missing this concept: {gap_concept} in {subject} — {topic}. "
        f"Create a 3-day study plan.\n"
        f"Respond ONLY in this JSON format (no markdown):\n"
        f"{{\n"
        f"  \"day1\": {{\"explanation\": \"...\", \"exercises\": [\"q1\", \"q2\", \"q3\"]}},\n"
        f"  \"day2\": {{\"explanation\": \"...\", \"exercises\": [\"q1\", \"q2\", \"q3\"]}},\n"
        f"  \"day3\": {{\"explanation\": \"...\", \"exercises\": [\"q1\", \"q2\", \"q3\"]}}\n"
        f"}}"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
        )
        
        content = response.choices[0].message.content.strip()
        plan = json.loads(content)
        
        video_data = find_video(gap_concept)
        plan["video"] = video_data
        
        return plan
    except Exception:
        return {"error": "Failed to generate plan"}
