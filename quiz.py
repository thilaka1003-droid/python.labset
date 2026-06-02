
import random
import os

questions = {
    "Capital of India": "New Delhi",
    "Capital of Japan": "Tokyo",
    "Capital of France": "Paris",
    "Capital of Germany": "Berlin",
    "Capital of Italy": "Rome",
    "Capital of China": "Beijing",
    "Capital of Russia": "Moscow",
    "Capital of Canada": "Ottawa",
    "Capital of Australia": "Canberra",
    "Capital of Brazil": "Brasilia"
}

answers = list(questions.values())

# Generate 5 quiz patterns
for i in range(1, 6):

    quiz_name = "Quiz" + str(i) + ".txt"
    key_name = "AnswerKey" + str(i) + ".txt"

    quiz = open(quiz_name, "w")
    key = open(key_name, "w")

    q_list = list(questions.keys())
    random.shuffle(q_list)

    for j in range(10):

        question = q_list[j]
        correct = questions[question]

        options = answers.copy()
        options.remove(correct)

        wrong = random.sample(options, 3)
        wrong.append(correct)

        random.shuffle(wrong)  
# Write question
        quiz.write(str(j + 1) + ". " + question + "\n")

        letters = ["A", "B", "C", "D"]

        for k in range(4):
            quiz.write(letters[k] + ". " + wrong[k] + "\n")

        quiz.write("\n")

        # Write answer key
        answer = letters[wrong.index(correct)]
        key.write(str(j + 1) + ". " + answer + "\n")

    quiz.close()
    key.close()

    # Display created files
    print(quiz_name, "created")
    print(key_name, "created")

# Show location where files are saved
print("\nFiles are saved in:")
print(os.getcwd())