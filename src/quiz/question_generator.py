import json
import openai
from src.config.settings import OPENAI_API_KEY, DEMO_MODE

if not DEMO_MODE:
    client = openai.OpenAI(api_key=OPENAI_API_KEY)

def generate_questions(subject, topic, difficulty, count=5):
    if DEMO_MODE:
        return [
            {
                "question": f"What is the first step when adding fractions with different denominators?",
                "options": {
                    "A": "Add the numerators directly",
                    "B": "Find a common denominator first",
                    "C": "Multiply both fractions",
                    "D": "Subtract the denominators"
                },
                "answer": "B"
            },
            {
                "question": "Which of these fractions is equivalent to 1/2?",
                "options": {
                    "A": "2/3",
                    "B": "3/4", 
                    "C": "4/8",
                    "D": "3/5"
                },
                "answer": "C"
            },
            {
                "question": "What is 1/3 + 1/3?",
                "options": {
                    "A": "2/6",
                    "B": "2/3",
                    "C": "1/6",
                    "D": "2/9"
                },
                "answer": "B"
            },
            {
                "question": "Which denominator would you use to add 1/4 and 1/6?",
                "options": {
                    "A": "10",
                    "B": "24",
                    "C": "12",
                    "D": "8"
                },
                "answer": "C"
            },
            {
                "question": "What is 3/4 - 1/4?",
                "options": {
                    "A": "2/4",
                    "B": "1/2",
                    "C": "Both A and B are correct",
                    "D": "3/8"
                },
                "answer": "C"
            }
        ]

    system_prompt = "You are an expert teacher creating quiz questions."
    
    user_prompt = (
        f"Generate {count} multiple-choice questions about {topic} in {subject} at {difficulty} level. "
        f"Each question must have exactly 4 options labeled A, B, C, D and one correct answer.\n"
        f"Respond ONLY in this JSON format (no markdown, no extra text):\n"
        f"[\n"
        f"  {{\n"
        f"    \"question\": \"...\",\n"
        f"    \"options\": {{\"A\": \"...\", \"B\": \"...\", \"C\": \"...\", \"D\": \"...\"}},\n"
        f"    \"answer\": \"A\"\n"
        f"  }}\n"
        f"]"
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
        return json.loads(content)
    except Exception:
        return []
