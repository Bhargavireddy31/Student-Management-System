import json
import os

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }

class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        self.load_students()

    def load_students(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                self.students = [Student(**s) for s in data]
        else:
            self.students = []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

    def add_student(self, student):
        if any(s.student_id == student.student_id for s in self.students):
            print("❌ Error: Student ID must be unique.")
            return
        self.students.append(student)
        self.save_students()
        print("✅ Student added successfully!")

    def update_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                new_name = input("Enter new name: ")
                new_grade = input("Enter new grade: ")
                s.name = new_name
                s.grade = new_grade
                self.save_students()
                print("✅ Student updated!")
                return
        print("❌ Student not found.")

    def delete_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                self.save_students()
                print("✅ Student deleted!")
                return
        print("❌ Student not found.")

    def list_students(self):
        if not self.students:
            print("📂 No records found.")
            return

        print("\n--- Student Records ---")
        print(f"{'ID':<10}{'Name':<20}{'Grade':<10}")
        print("-" * 40)

        for s in self.students:
            print(f"{s.student_id:<10}{s.name:<20}{s.grade:<10}")

def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            student = Student(sid, name, grade)
            manager.add_student(student)

        elif choice == "2":
            sid = input("Enter ID to update: ")
            manager.update_student(sid)

        elif choice == "3":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("👋 Exiting program...")
            break

        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()