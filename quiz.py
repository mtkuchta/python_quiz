class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.user_answers = []


    def check_answer(self, question, answer):
        answers=['a', 'b', 'c', 'd']
        if question['correct_answer_index'] == answers.index(answer):
            self.user_answers.append(1)
            print('Prawidłowa odpowiedź!')
        else:
            self.user_answers.append(0)
            print("Zła odpowiedź :(")


    def calculate_score(self):
        score = sum(self.user_answers)
        return score


    def show_correct_answers(self):
        print('')
        if self.calculate_score() ==len(self.questions):
            print('Wszystkie odpowiedzi poprawne!')
            return

        print('Poprawne odpowiedzi: ')
        for index,question in enumerate(self.questions):
            if self.user_answers[index]!=1:
                correct_answer = question['correct_answer_index']
                print('')
                print(question['question'])
                print(question['answers'][correct_answer])