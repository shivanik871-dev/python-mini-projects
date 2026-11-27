import json
import os

FILE = "students.json"

class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {"id": self.id, "name": self.name, "grade": self.grade}

class StudentManager:
    def __init__(self):
        self.students = self.load_data()

    def load_data(self):
        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                data = json.load(f)
                return [Student(d["id"], d["name"], d["grade"]) for d in data]
        return []

    def save_data(self):
        with open(FILE, "w") as f:
            json.dump([s.to_dict() for s in self.students], f, indent=2)

    def add_student(self):
        sid = input("Enter Student ID: ").strip()
        if any(s.id == sid for s in self.students):
            print("Error: ID already exists!")
            return
        name = input("Enter Name: ").strip()
        grade = input("Enter Grade: ").strip()
        self.students.append(Student(sid, name, grade))
        self.save_data()
        print("Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No students found.")
            return
        print(f"\n{'ID':<10} {'Name':<20} {'Grade':<10}")
        print("-" * 40)
        for s in self.students:
            print(f"{s.id:<10} {s.name:<20} {s.grade:<10}")

    def update_student(self):
        sid = input("Enter ID to update: ").strip()
        for s in self.students:
            if s.id == sid:
                s.name = input(f"New Name ({s.name}): ") or s.name
                s.grade = input(f"New Grade ({s.grade}): ") or s.grade
                self.save_data()
                print("Updated!")
                return
        print("Student not found.")

    def delete_student(self):
        sid = input("Enter ID to delete: ").strip()
        self.students = [s for s in self.students if s.id != sid]
        self.save_data()
        print("Deleted if existed.")

def main():
    manager = StudentManager()
    while True:
        print("\n1. Add  2. View  3. Update  4. Delete  5. Exit")
        choice = input("Choose: ")
        if choice == "1": manager.add_student()
        elif choice == "2": manager.view_students()
        elif choice == "3": manager.update_student()
        elif choice == "4": manager.delete_student()
        elif choice == "5": break
        else: print("Invalid choice")

if __name__ == "__main__":
    main()