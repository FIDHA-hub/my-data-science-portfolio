class Student:
    def __init__(self, student_id, name, mark):
        self.student_id = student_id
        self.name = name
        self.mark = mark

    def display(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Mark:", self.mark)


class StudentManagement:
    def __init__(self):
        self.students = {}

    def add_student(self):
        try:
            student_id = int(input("Enter student ID:"))

            if student_id in self.students:
                print("Student already exists!")
                return

            name = input("Enter student name:")
            mark = int(input("Enter student mark:"))

            obj = Student(student_id, name, mark)
            self.students[student_id] = obj

            print("Student added successfully!")

        except ValueError:
            print("Invalid input!")

    def search_student(self):
        try:
            student_id = int(input("Enter student ID:"))

            if student_id in self.students:
                print("Student found!")
                self.students[student_id].display()
            else:
                print("Student not found!")

        except ValueError:
            print("Invalid student ID!")

    def update_mark(self):
        try:
            student_id = int(input("Enter student ID:"))

            if student_id in self.students:
                mark = int(input("Enter new mark:"))
                self.students[student_id].mark = mark
                print("Mark updated successfully!")
            else:
                print("Student not found!")

        except ValueError:
            print("Invalid input!")

    def delete_student(self):
        try:
            student_id = int(input("Enter student ID:"))

            if student_id in self.students:
                del self.students[student_id]
                print("Student deleted successfully!")
            else:
                print("Student not found!")

        except ValueError:
            print("Invalid input!")

    def display_students(self):
        if len(self.students) == 0:
            print("No students available!")
        else:
            for student in self.students.values():
                student.display()
                print("----------------")


obj = StudentManagement()

while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Mark")
    print("4. Delete Student")
    print("5. Display Students")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice:"))

        if choice == 1:
            obj.add_student()
        elif choice == 2:
            obj.search_student()
        elif choice == 3:
            obj.update_mark()
        elif choice == 4:
            obj.delete_student()
        elif choice == 5:
            obj.display_students()
        elif choice == 6:
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")
