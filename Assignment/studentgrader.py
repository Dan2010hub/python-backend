def student_grader():

    students = [
        {"name": "Ada", "score": 85},
        {"name": "John", "score": 45},
        {"name": "Peter", "score": 67},
        {"name": "Mary", "score": 32},
        {"name": "David", "score": 75}
    ]

    passed = 0
    failed = 0

    for student in students:
        name = student["name"]
        score = student["score"]

        if score >= 70:
            grade = "A - Excellent"
        elif score >= 60:
            grade = "B - Very Good"
        elif score >= 50:
            grade = "C - Good"
        elif score >= 40:
            grade = "D - Pass"
        else:
            grade = "F - Fail"

        print(name, "-", grade)

        if score >= 40:
            passed += 1
        else:
            failed += 1

   
    print(f"Total passed: {passed} ")
    print(f"Total failed: {failed} ")

student_grader()



