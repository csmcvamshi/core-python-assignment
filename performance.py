def calculate_average(marks):
    return round(sum(marks) / len(marks), 2)

students = eval(input("students = "))

averages = {}
for name, marks in students.items():
    averages[name] = calculate_average(marks)

top_performer = max(averages, key=averages.get)

print("Average Marks:", averages)
print("Top Performer:", '"' + top_performer + '"')
