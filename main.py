from database import add_student, view_all, search_student

while True:
    print("\n--- Student Result Management System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = input("Roll No: ")
        name = input("Name: ")
        maths = int(input("Maths Marks: "))
        science = int(input("Science Marks: "))
        english = int(input("English Marks: "))
        add_student(roll, name, maths, science, english)

    elif choice == "2":
        students = view_all()
        for s in students:
            total = s[2] + s[3] + s[4]
            per = total / 3
            result = "PASS" if per >= 35 else "FAIL"
            print(f"{s[0]} | {s[1]} | Total: {total} | {per:.1f}% | {result}")

    elif choice == "3":
        roll = input("Enter Roll No to search: ")
        s = search_student(roll)
        if s:
            total = s[2] + s[3] + s[4]
            print(f"Found: {s[1]} | Marks: {s[2]}, {s[3]}, {s[4]} | Total: {total}")
        else:
            print("Student Not Found!")

    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid Choice!")
