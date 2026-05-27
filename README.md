# GPA Evaluator (Python CLI)

A simple interactive Python script that allows users to enter grades, calculate their average GPA, and check whether they meet a target goal.

## Features
- Enter grades one at a time
- Stop input by typing `0`
- Enter a goal GPA
- Program reports whether the goal is met
- Beginner‑friendly Python example using loops, lists, and functions

## How It Works
The script:
1. Collects grades from the user
2. Calculates the average
3. Compares it to the user’s goal
4. Prints either **"Goal met!"** or **"Below goal."**

## Code
```python
def evaluate_gpa(grades, goal):
    if len(grades) == 0:
        return "No grades entered."
    total = 0
    for grade in grades:
        total += grade
    avg = total / len(grades)
    if avg >= goal:
        return "Goal met!"
    else:
        return "Below goal."

grade_list = []
print("Enter grades (Type '0' to finish):")
while True:
    user_input = float(input("> "))
    if user_input == 0:
        break
    grade_list.append(user_input)

user_goal = float(input("What is your goal GPA? "))
result = evaluate_gpa(grade_list, user_goal)
print(result)
