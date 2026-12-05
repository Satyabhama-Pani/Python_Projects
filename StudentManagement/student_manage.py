# Student class 
class Student:
    college = "United Institute Of Management"
    def __init__(self,name,roll,marks,classes):
        self.name = name
        self.roll = roll
        self.marks = marks
        self.classes = classes 
    def display(self):
        print("\n"+ "*"*30)
        print(f"{"Student Details":^30}")
        print("*"*30)
        print(f"Name: {self.name}")
        print(f"Roll No.: {self.roll}")
        print(f"Marks: {self.marks}")
        print(f"College: {self.college}")
# School Class
class School:
    students = []
    class_teachers = {
        1: "Anjali Sharma",
        2: "Rahul Verma",
        3: "Priya Singh",
        4: "Amit Kumar",
        5: "Neha Gupta",
        6: "Rohit Mishra",
        7: "Pooja Vishwakarma",
        8: "Arjun Pandey",
        9: "Sneha Patel",
        10: "Vikash Tiwari",
        11: "Kavita Joshi",
        12: "Saurabh Saxena"
    }
    # Menu Method 
    def menu(self):
        print("\n"+ "-"*40)
        print(f"{"🎓Student Management System":^40}")
        print("-"*40)
        print(f'''
            1. Add Student
            2. View Students
            3. Search Student
            4. Update Marks
            5. Delete Student
            6. View Class Wise Student 
            7. Show Class teacher
            8. Exit
            ''')
    # Add Students
    def add_student(self):
        try:
            self.name = input("Enter a name: ")
            self.roll = int(input("Enter roll number: "))
            self.marks = int(input("Enter marks: "))
            self.classes = int(input("Enter Class of Student(1-12): "))
        except ValueError as v:
            print(f"Error : {v}")
            return
        #  If marks is less than 60 student will not be added
        if self.marks >= 60:
            s = Student(self.name,self.roll,self.marks,self.classes)
            self.students.append(s)
            print("\nAdded Succesfully")
        else:
            print("Not qualified in admission test to added")

    #  View Students
    def view_students(self):
        if len(self.students) > 0:
            for student in self.students:
                student.display()
        else:
            print("No records added yet")
            
    #  Search student based on roll 
    def search_student(self):
        found = False
        try:
            self.search_roll = int(input("Enter roll number to search the student: "))
        except ValueError as v:
            print(f"Error: {v}")
            return 
        for student in self.students:
            if student.roll == self.search_roll:
                found = True
                print("Student Found")
                student.display()
                break
        if not found:
            print("Student not found") 

    # Update student marks based on roll number
    def update_marks(self):
        found = False
        try:
            search_roll = int(input("Enter roll number to search the student: "))
            up_marks = int(input("Enter updated/new marks:"))
        except ValueError as v:
            print(f"Error: {v}")
            return
        for student in self.students:
            if student.roll == search_roll:
                found = True
                student.marks = up_marks
                print("Marks Updated successfully")
                student.display()
                break
        if not found:
            print("Student not found! Marks can't be updated") 

    # Delete student 
    def delete_student(self):
        try:
            roll = int(input("Enter roll number:"))
        except ValueError as v:
            print(f"Error: {v}")
            return
        for student in self.students:
            if student.roll == roll:
                self.students.remove(student)
                print("Student removed successfully")
                break
        else:
            print("Student not found")
    # View class wise student
    def view_class_wise_student(self):
        class_no = int(input("Enter class number: "))
        found = False

        for student in self.students:
            if student.classes == class_no:
                found = True
                print(f"Name: {student.name}")
                print(f"Roll no.: {student.roll}")
                print(f"Marks: {student.marks}")
                print(f"Class: {student.classes}")
                print("-"*30)

        if not found:
            print("No Student found in this class")
    # view class teacher
    def show_class_teacher(self):
        class_no = int(input("Enter class number: "))
        if class_no in self.class_teachers:
            print(f"Class Teacher: {self.class_teachers[class_no]}")
            print(f"Class: {class_no}")
        else:
            print("Invalid class")
    # Exit program
    def exit_program(self):
        print("Thankyou!!")

if __name__ == "__main__":
    school = School()
    ch = "yes"
    while ch =="yes":
        school.menu()
        choice = int(input("Enter your choice(1-8):"))

        actions = {
                1: school.add_student,
                2: school.view_students,
                3: school.search_student,
                4: school.update_marks,
                5: school.delete_student,
                6: school.view_class_wise_student,
                7: school.show_class_teacher,
                8: school.exit_program
            }
        
        if choice in actions:
            actions[choice]()
            if choice == 8:
                break
        else:
            print("Invalid choice! Try again")
        ch = input("Do you want to continue(yes/no)? ").lower()
        