class StudentDatabase:
    student_list = []
    @classmethod
    def add_student(cls, student_obj):
        cls.student_list.append(student_obj)

    @classmethod
    def view_all_students(cls):
        if not cls.student_list:
            print("No students found in the database.")
            return
        print("\n--- All Students ---")
        for s in cls.student_list:
            s.view_student_info()
            print("------------------------")


class Student:
    def __init__(self, student_id, name, department, is_enrolled=False):
        self.__student_id = student_id
        self.__name = name
        self.__department = department
        self.__is_enrolled = is_enrolled
        StudentDatabase.add_student(self)

    def get_student_id(self):
        return self.__student_id

    def enroll_student(self):
        if self.__is_enrolled:
            print(f"⚠️ Student {self.__student_id} is already enrolled!")
        else:
            self.__is_enrolled = True
            print(f"✅ Student {self.__student_id} has been enrolled successfully.")

    def drop_student(self):
        if not self.__is_enrolled:
            print(f"⚠️ Student {self.__student_id} is not currently enrolled!")
        else:
            self.__is_enrolled = False
            print(f"🚫 Student {self.__student_id} has been dropped successfully.")

    def view_student_info(self):
        status = "Enrolled" if self.__is_enrolled else "Not Enrolled"
        print(f"ID: {self.__student_id}\nName: {self.__name}\nDepartment: {self.__department}\nStatus: {status}")


s1 = Student(101, "Alice Rahman", "CSE", True)
s2 = Student(102, "Babul Islam", "EEE", False)
s3 = Student(103, "Chowdhury Anik", "BBA", True)

def find_student_by_id(student_id):
    for student in StudentDatabase.student_list:
        if student.get_student_id() == student_id:
            return student
    return None


def menu():
    while True:
        print("\n======= Student Database Menu =======")
        print("1. View All Students")
        print("2. Enroll Student")
        print("3. Drop Student")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice (1-4): "))
        except ValueError:
            print("⚠️ Invalid input! Please enter a number (1-4).")
            continue

        if choice == 1:
            StudentDatabase.view_all_students()

        elif choice == 2:
            try:
                sid = int(input("Enter student ID to enroll: "))
                student = find_student_by_id(sid)
                if student:
                    student.enroll_student()
                else:
                    print("❌ Invalid student ID! Student not found.")
            except ValueError:
                print("⚠️ Please enter a valid numeric student ID.")

        elif choice == 3:
            try:
                sid = int(input("Enter student ID to drop: "))
                student = find_student_by_id(sid)
                if student:
                    student.drop_student()
                else:
                    print("❌ Invalid student ID! Student not found.")
            except ValueError:
                print("⚠️ Please enter a valid numeric student ID.")

        elif choice == 4:
            print("👋 Exiting the system. Goodbye!")
            break

        else:
            print("⚠️ Invalid option! Please select between 1 and 4.")

if __name__ == "__main__":
    menu()
