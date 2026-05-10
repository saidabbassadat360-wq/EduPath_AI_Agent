from src.quiz.question_generator import generate_questions

class AdaptiveEngine:
    def __init__(self, subject, topic):
        self.subject = subject
        self.topic = topic
        self.difficulty = "medium"
        self.history = []

    def record_answer(self, question, selected, correct_answer) -> bool:
        was_correct = (selected == correct_answer)
        self.history.append({
            "question": question,
            "selected": selected,
            "correct": correct_answer,
            "was_correct": was_correct
        })

        if was_correct:
            if self.difficulty == "easy":
                self.difficulty = "medium"
            elif self.difficulty == "medium":
                self.difficulty = "hard"
        else:
            if self.difficulty == "hard":
                self.difficulty = "medium"
            elif self.difficulty == "medium":
                self.difficulty = "easy"

        return was_correct

    def get_next_questions(self, count=3) -> list:
        return generate_questions(self.subject, self.topic, self.difficulty, count)

    def get_score(self) -> dict:
        total = len(self.history)
        if total == 0:
            return {"total": 0, "correct": 0, "percentage": 0}
            
        correct_count = sum(1 for item in self.history if item["was_correct"])
        percentage = round((correct_count / total) * 100)
        
        return {
            "total": total,
            "correct": correct_count,
            "percentage": percentage
        }
