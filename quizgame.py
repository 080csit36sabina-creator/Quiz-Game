# Quiz Game Project

questions = [
    {
        "question": "What is the capital of Nepal?",
        "options": ["A. Pokhara", "B. Kathmandu", "C. Lalitpur", "D. Biratnagar"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["A. Python", "B. HTML", "C. C", "D. Java"],
        "answer": "B"
    },
    {
        "question": "What is 5 + 3?",
        "options": ["A. 6", "B. 7", "C. 8", "D. 9"],
        "answer": "C"
    }
]

score = 0

print("----- Welcome to Quiz Game -----\n")

for q in questions:
    print(q["question"])
    for option in q["options"]:
        print(option)
    
    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong answer.\n")

print("Quiz Finished!")
print("Your final score is:", score, "out of", len(questions))
