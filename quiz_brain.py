class QuizBrain : 
    def __init__(self, q_list):
        self.question_number = 0 
        self.question_list = q_list
        self.user_score = 0




    def still_has_question(self) : 
       return self.question_number < len(self.question_list)

        



    def next_question(self) :
        question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer =  input(f"Q.{self.question_number}: {question.text}.(True/False)?:")
        self.chek_answer(user_answer, question.answer)
    


    def chek_answer(self,user_answer, correct_answer): 
        if user_answer.lower() == correct_answer.lower() :
            self.user_score +=1
            print("u got it , right")
        else : 
            print("not correct")
        print(f"the right answer is {correct_answer}\n ur current score is {self.user_score}")
