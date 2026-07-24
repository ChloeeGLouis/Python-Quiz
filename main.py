from Question import Question
import json

# reading data from JSON file
with open('questions.json', 'r') as file:
    json_data = json.load(file)

questions = []  # stores all the question
score = 0   # player score
answered_incorrectly = []  # stores all questions answered incorrectly
correct_answers = []  # stores the correct answers to questions answered incorrectly

# inserts each question, its choices and answer into the questions array
for item in json_data:
    q = Question(
        question=item['question'],
        choices=item['choices'],
        answer=item['answer']
    )
    questions.append(q)

print("For each question, please enter your choice using the corresponding letter (A, B, C, or D)")
# loops through each question
try:
    for question in questions:
        choices_str = "\n".join(question.choices) + "\n"
        # prompts user and displays question and choices
        user_answer = input(question.question + "\n" + choices_str).upper()
        # if user enters invalid input, loop until input is valid
        while user_answer != "A" and user_answer != "B" and user_answer != "C" and user_answer != "D":
            user_answer = input("Please enter a valid choice (A, B, C, or D).\n").upper()
        # if the answer is correct, increment score by 1
        if user_answer == question.answer[0]:
            score += 1
        else:
            answered_incorrectly.append(question.question)
            correct_answers.append(question.answer)

    # print final score
    print("You answered " + str(score) + "/" + str(len(questions)) + " correctly.a")

    # message to display to the user based on her/his score
    if score >= 18:
        print("Eksèlan! You have a strong grasp of Haitian Creole basics.")
    else:
        if score >= 14:
            print("Byen fèt! Solid understanding, with a little more practice, you'll have this down.")
        elif score >= 10:
            print("Pa mal! You've about half way their. Keep practicing to build fluency.")
        else:
            print("Kontinye eseye! Everyone starts somewhere — review the vocabulary and try again.")

    if score < 20:
        print("\nHere are the questions you answered incorrectly and the correct answers:")
        for i in range (len(answered_incorrectly)):
            print("Q: " + answered_incorrectly[i] + "\nA: " + correct_answers[i] + "\n")

except KeyboardInterrupt as err:
    print("EXCEPTION: KeyboardInterrupt - Program unexpectedly terminated")