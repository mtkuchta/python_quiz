from quiz import Quiz
from question_API import QuestionAPI
from run_quiz import run_quiz

from openai import OpenAI
import os


client =OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

if __name__ == "__main__":
   print("Witaj w quizie o podstawach Pythona.")
   print("Dostaniesz 5 pytań. Odpowiadaj: a, b, c lub d.\n")

   api = QuestionAPI(client)
   questions = api.get_questions()
   quiz = Quiz(questions)
   run_quiz(questions,quiz)



