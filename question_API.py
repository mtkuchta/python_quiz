import json


class QuestionAPI():
    def __init__(self, client):
        self.client = client

    def get_questions(self):

        try:
            response = self.client.responses.create(
                input=[
                    {"role": "system", "content": "Tworzysz quiz o podstawach Python."},
                    {"role": "user",
                     "content": "Wygeneruj 5 pytań, wraz z odpowiedziami a,b,c,d. Tylko jedna odpowiedź jest poprawna"}
                ],
                model="gpt-5.2",
                text={
                    "format": {
                        "type": "json_schema",
                        "name": "quiz_schema",
                        "schema": {
                            "type": "object",
                            "properties": {
                                "questions": {
                                    "type": "array",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "question": {"type": "string"},
                                            "answers": {
                                                "type": "array",
                                                "items": {"type": "string"},
                                                "minItems": 4,
                                                "maxItems": 4
                                            },
                                            "correct_answer_index": {
                                                "type": "integer",
                                                "minimum": 0,
                                                "maximum": 3
                                            }
                                        },
                                        "required": [
                                            "question",
                                            "answers",
                                            "correct_answer_index"
                                        ],
                                        "additionalProperties": False
                                    }
                                }
                            },
                            "required": ["questions"],
                            "additionalProperties": False
                        }
                    }
                }
            )

            json_string = response.output[0].content[0].text
            return json.loads(json_string)['questions']

        except Exception as e:
            print("Wystąpił błąd", e)
