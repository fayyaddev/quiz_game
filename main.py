from question_model import Question
from data import question_data 
from quiz_brain import QuizBrain





question_bank = []

for item in question_data : 
   questions = Question(item['question'], item['correct_answer'])
   question_bank.append(questions)


quiz_brain = QuizBrain(question_bank)
while quiz_brain.still_has_question() :
    quiz_brain.next_question()
print(f"ur final score is {quiz_brain.user_score}/{quiz_brain.question_number}")
