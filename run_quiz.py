def run_quiz(questions,quiz):

    for index, question in enumerate(questions):
        user_input = None

        print(f"\nPytanie {index + 1}")
        print(question['question'])
        print('')

        for answer in question['answers']:
            print(answer)

        while user_input not in ['a', 'b', 'c', 'd']:
            print('')
            user_input = input("Twoja odpowiedź(a,b,c lub d): ").lower()

        quiz.check_answer(question, user_input)

    print(f"\nTwój wynik to: {quiz.calculate_score()} pkt.")
    quiz.show_correct_answers()