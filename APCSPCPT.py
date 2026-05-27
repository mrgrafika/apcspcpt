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
