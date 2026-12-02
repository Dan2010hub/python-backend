def attendace():
    total_students = int(input("Enter total number of students: "))

    present = 0
    absent = 0

    if total_students <= 0:
        print("Enter a valid number of students.")
    else:
        for student_number in range(total_students):
            answer = input(
                f"Student {student_number + 1}: Present? (y/n): "
            ).strip().lower()

            if answer == "y":
                present += 1
            else:
                absent += 1

        attendance_percentage = (present / total_students) * 100

        print("Present:", present)
        print("Absent:", absent)
        print("Attendance:", attendance_percentage, "%")

        if attendance_percentage < 70:
            print("Low attendance - inform principal")
        else:
            print("Good attendance")

attendace()