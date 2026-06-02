

# KBC Quiz Game in Python

questions = [
    ["What is the capital of India?", "Delhi", 1000],
    ["Which planet is known as the Red Planet?", "Mars", 2000],
    ["How many days are there in a week?", "7", 5000],
    ["Who developed Python?", "Guido van Rossum", 10000]
]

total_money = 0

print("🎉 Welcome to KBC Quiz Game 🎉")

for question in questions:
    print("\n--------------------------------")
    print(question[0])

    user_answer = input("Your Answer: ")

    if user_answer.lower() == question[1].lower():
        print("✅ Correct Answer!")
        total_money = question[2]
        print(f"You won ₹{total_money}")
    else:
        print("❌ Wrong Answer!")
        print(f"Correct Answer: {question[1]}")
        break

print("\n==============================")
print(f"🏆 Final Prize Money: ₹{total_money}")
print("Thanks for Playing!")

