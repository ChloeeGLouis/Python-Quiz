from Question import Question
import json

# reading data from JSON file
with open('questions.json', 'r') as file:
    json_data = json.load(file)

questions = []  # stores all the question
score = 0   # player score

# inserts each question, its choices and answer into the questions array
for item in json_data:
    q = Question(
        question=item['question'],
        choices=item['choices'],
        answer=item['answer']
    )
    questions.append(q)

# loops through each question
for question in questions:
    choices_str = "\n".join(question.choices) + "\n"
    # prompts user and displays question and choices
    user_answer = input(question.question + "\n" + choices_str).upper()
    # if user enters invalid input, loop until input is valid
    while user_answer != "A" and user_answer != "B" and user_answer != "C" and user_answer != "D":
        user_answer = input("Please enter a valid choice (A, B, C, D).\n").upper()
    # if the answer is correct, increment score by 1
    if user_answer == question.answer:
        score += 1

# print final score
print("You answered " + str(score) + "/" + str(len(questions)) + " correct!")