import openai
from src.config.settings import OPENAI_API_KEY

# Set up the OpenAI client with the API key from settings
client = openai.OpenAI(api_key=OPENAI_API_KEY)

def explain_homework(question_text, gap_concept=None) -> str:
    system_prompt = (
        "You are a patient teacher helping a student understand their homework.\n"
        "Explain step by step. Show the method, not just the answer.\n"
        "Use simple language suitable for middle school students."
    )
    
    if gap_concept:
        system_prompt += (
            f"\nNote: this student's identified learning gap is: {gap_concept}.\n"
            f"If this question relates to that gap, connect your explanation back to it."
        )
        
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question_text}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return "Sorry, I could not explain that right now. Please try again."
