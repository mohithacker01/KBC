mcq_questions = [
    "1) What is the output of print(2 + 3 * 2)?\nA) 10\nB) 8\nC) 12\nD) 7",
    "2) Which keyword is used to define a function in Python?\nA) func\nB) def\nC) define\nD) function",
    "3) What is the correct file extension for Python files?\nA) .python\nB) .pt\nC) .py\nD) .p",
    "4) Which data type is mutable in Python?\nA) Tuple\nB) String\nC) List\nD) Integer",
    "5) What does len() function do?\nA) Finds largest number\nB) Finds length of object\nC) Adds numbers\nD) Converts type",
    "6) Which of these is used for comments in Python?\nA) //\nB) ##\nC) #\nD) **",
    "7) What is the output of print(type(10))?\nA) <class 'float'>\nB) <class 'str'>\nC) <class 'int'>\nD) <class 'bool'>",
    "8) Which loop is used to repeat a block of code?\nA) repeat\nB) for\nC) loop\nD) whileloop",
    "9) What is the output of print(5 // 2)?\nA) 2.5\nB) 2\nC) 3\nD) 5",
    "10) Which of these is used to take input from user?\nA) input()\nB) scan()\nC) read()\nD) get()",
    "11) What does break do in loops?\nA) Stops the program\nB) Exits the loop\nC) Skips one iteration\nD) Repeats loop forever",
    "12) Which symbol is used for exponent in Python?\nA) ^\nB) **\nC) //\nD) %"
]

# ✅ correct answers in order (1-4)
answers = [2, 2, 3, 3, 2, 3, 3, 2, 2, 1, 2, 2]

score = 0

for i in range(len(mcq_questions)):
    print("\n" + mcq_questions[i])
    
    user_ans = int(input("Enter your answer (1-4): "))
    
    if user_ans == answers[i]:
        print("✅ Correct!")
        score += 1
    else:
        print("❌ Wrong!")

print(f"\n🎯 Your Final Score: {score}/{len(mcq_questions)}")
