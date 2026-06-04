score = 0

print("Welcome to the General Knowledge Quiz!")
print("--------------------------------------")

# Question 1
answer = input("1. What is the capital of France? ")

if answer.lower() == "paris":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Paris.")

# Question 2
answer = input("\n2. Which planet is known as the Red Planet? ")

if answer.lower() == "mars":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Mars.")

# Question 3
answer = input("\n3. What is the largest ocean on Earth? ")

if answer.lower() == "pacific ocean":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Pacific Ocean.")

print("\nQuiz Completed!")
print("Your Final Score:", score, "/ 3")