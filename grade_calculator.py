subject =["Math", "Science", "English", "History", "Art"]
marks = []
for subject in subject:
    mark = float(input(f"Enter marks for {subject}(0-100): "))
    while mark < 0 or mark > 100:
        print("Invalid input. Please enter a value between 0 and 100.")
        mark = float(input(f"Enter marks for {subject}(0-100): "))
    marks.append(mark)
total_marks = sum(marks)
Average_marks = total_marks / len(marks)
print(f"Total Marks: {total_marks}")
print(f"Average Marks: {Average_marks}")
if Average_marks >= 90:
    print("Grade: A")
elif Average_marks >= 80:
    print("Grade: B")
elif Average_marks >= 70:
    print("Grade: C")
elif Average_marks >= 60:
    print("Grade: D")
else:
    print("Grade: F")