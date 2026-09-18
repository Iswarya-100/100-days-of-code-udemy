from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for qn in question_data:
    qn_text = qn["question"]
    qn_answer = qn["correct_answer"]
    new_question = Question(qn_text, qn_answer)
    question_bank.append(new_question)

quiz = QuizBrain(question_bank)

while quiz.still_has_questions():
    quiz.next_question()

print("you've completed the quiz")
print(f"your final score was {quiz.score} / {quiz.question_number}")