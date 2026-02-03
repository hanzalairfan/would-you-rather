import random

print("Would you rather?\n")

wyr_options = [
    ("Eat cheetos with ice cream?", "Sleep in a toilet?"),
    ("Wear makeup?", "Kiss a beggar?"),
    ("Eat ketchup with rice?", "Make TikToks?")
]

a, b = random.choice(wyr_options)
print("1.", a)
print("2.", b)
input("\nPick 1 or 2: ")

print("\n--- QUIZ TIME ---\n")

questions = {
    "What is the capital of USA?": "washington dc",
    "Who is the father of atomic bomb?": "oppenheimer",
    "Where is Eiffel Tower located?": "paris",
    "Who are the Dutch?": "netherlands people",
    "What is Chrome?": "browser"
}

score = 0

for q, correct_answer in questions.items():
    print(q)
    user_answer = input("Your answer: ").lower().strip()

    if user_answer == correct_answer:
        print("Correct!\n")
        score += 1
    else:
        print("Wrong!\n")

print(f"Your final score: {score}/{len(questions)}")
