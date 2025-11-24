students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    print("\nEnter marks for 5 subjects:")
    subjects = ["Math", "Science", "English", "Computer", "Social Studies"]
    marks = []

    for sub in subjects:
        score = float(input(f"{sub}: "))
        marks.append(score)

    record = {
        "name": name,
        "roll": roll,
        "marks": marks
    }

    students.append(record)
    print("Student record added successfully.\n")


def calculate_result(marks):
    total = sum(marks)
    percentage = total / 5

    if percentage >= 85:
        grade = "Excellent"
    elif percentage >= 70:
        grade = "Good"
    elif percentage >= 50:
        grade = "Average"
    else:
        grade = "Weak"

    return total, percentage, grade


def view_all():
    if not students:
        print("No student records found.\n")
        return

    for s in students:
        total, pct, grade = calculate_result(s["marks"])
        print("---------------------------")
        print(f"Name : {s['name']}")
        print(f"Roll : {s['roll']}")
        print(f"Marks: {s['marks']}")
        print(f"Total: {total}")
        print(f"Percentage: {pct:.2f}%")
        print(f"Performance: {grade}")
    print()


def save_to_file():
    with open("student_report.txt", "w") as f:
        for s in students:
            total, pct, grade = calculate_result(s["marks"])
            line = f"{s['name']} | {s['roll']} | {total} | {pct:.2f}% | {grade}\n"
            f.write(line)

    print("Data saved to student_report.txt\n")


def main():
    while True:
        print("1. Add Student")
        print("2. View All Records")
        print("3. Save to File")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all()
        elif choice == "3":
            save_to_file()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.\n")


main()
