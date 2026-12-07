questions = [
    ("Python is a programming language.", True),
    ("The sun rises in the west.", False),
    ("2 + 2 = 4.", True),
    ("Afghanistan is in Europe.", False),
    ("A week has 7 days.", True)
]

score = 0

print("🎮 True or False Quiz")
print("---------------------")

for question, answer in questions:
    print("\n" + question)

    user_answer = input("True or False: ").strip().lower()

    if user_answer == "true":
        user_answer = True
    else:
        user_answer = False

    if user_answer == answer:
        print("Correct! ✅")
        score += 1
    else:
        print("Wrong! ❌")

print("\n🎉 Game Over!")
print("Your score:", score, "/", len(questions))