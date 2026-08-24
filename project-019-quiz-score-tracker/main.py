questions = [
    {
        "question": "What programming language are we using?",
        "options": [
            "A. Java",
            "B. Python",
            "C. C++",
            "D. Ruby"
        ],
        "answer": "b"
    },
    {
        "question": "Which data structure stores key-value pairs?",
        "options": [
            "A. List",
            "B. Tuple",
            "C. Dictionary",
            "D. String"
        ],
        "answer": "c"
    },
    {
        "question": "Which keyword is used to create a function in Python?",
        "options": [
            "A. function",
            "B. func",
            "C. define",
            "D. def"
        ],
        "answer": "d"
    },
    {
        "question": "Which symbol is used to assign a value to a variable?",
        "options": [
            "A. ==",
            "B. =",
            "C. :",
            "D. !="
        ],
        "answer": "b"
    }
]


def ask_question(question):
    print(f"\n{question['question']}")

    for option in question["options"]:
        print(option)

    while True:
        answer = input("Your answer: ").lower()

        if answer in ["a", "b", "c", "d"]:
            return answer

        print("Please enter A, B, C, or D.")


def run_quiz():
    score = 0

    for question in questions:
        answer = ask_question(question)

        if answer == question["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect.")

    total_questions = len(questions)
    percentage = (score / total_questions) * 100

    print("\n=== Results ===")
    print(f"Score: {score}/{total_questions}")
    print(f"Percentage: {percentage:.0f}%")


print("=== Quiz ===")

run_quiz()