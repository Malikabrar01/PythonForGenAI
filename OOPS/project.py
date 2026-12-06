class Student :
    def __init__(self,name ,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.marks=marks

    def __str__(self):
        return f"Student name    :{self.name}\nStudent roll_no :{self.roll_no}\nStudent marks   :{self.marks}"

    def __lt__(self, other):
        return self.marks < other.marks

    def __eq__(self, other):
        return self.marks == other.marks

    

students=[]
def add_student():
    name=input("Enter student name :")
    roll_no=int(input("Enter student roll_no :"))
    try:
        marks=int(input("Enter student marks :"))
    except ValueError:
        print("Invalid input. Please enter a number for marks.")
        return
    student=Student(name,roll_no,marks)
    students.append(student) 
    print(f"Student '{name}' has been added to the list.\n")

def view_students():
    if not students:
        print("No students available.\n")
    else:
        print("Students in the list:")
        for index, student in enumerate(students, start=1):
            print(f"{index}. {student}")

def compare_students():
    if len(students) < 2:
        print("Not enough students to compare.\n")
        return

    print("Comparing the first two students:")
    student1 = students[0]
    student2 = students[1]

    if student1 < student2:
        print(f"{student1.name} has lower marks than {student2.name}.")
    elif student1 == student2:
        print(f"{student1.name} has equal marks to {student2.name}.")
    else:
        print(f"{student1.name} has higher marks than {student2.name}.")

def menu():
    while True:
        print("""
                Student Management App
                    1) Add Student
                    2) View Students
                    3) Compare Students
                    4) Exit
                """)
        choice=int(input("Enter your choice (1-4):"))
        if choice==1:
            add_student()
        elif choice==2:
            view_students()
        elif choice==3:
            compare_students()
        elif choice==4:
            print("Exiting the Student Management App. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.\n")

menu()