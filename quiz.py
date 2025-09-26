# Simple Quiz Game
questions = {
    "What is the capital of India?": "Delhi",
    "2 + 2 = ?": "4",
    "Which language is used for web apps?": "JavaScript"
}

score = 0
for q, ans in questions.items():
    user_ans = input(q + " ")
    if user_ans.strip().lower() == ans.lower():
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct answer: {ans}")

print(f"Your score: {score}/{len(questions)}")
