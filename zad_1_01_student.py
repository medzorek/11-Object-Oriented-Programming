# class definition
class Student():
    def __init__(self):
        self.name = ""
        self.age = 0
        self.course = ""

def main():
    # object creation based on the class
    student1 = Student()
    student2 = Student()
    student3 = Student()
    student1.name = "Dominic"
    student1.age = 19
    student2.name = "Olivia"
    student2.age = 21
    student1.course = "Computer Science"
    student2.course = "Mathematics"
    student3.name = "Alex"
    student3.age = 20
    student3.course = "Physics"

    print('LIST OF STUDENTS')
    print('================')
    print(f'{student1.name}, {student1.age} years old, {student1.course}')
    print(f'{student2.name}, {student2.age} years old, {student2.course}')
    print(f'{student3.name}, {student3.age} years old, {student3.course}')

if __name__ == "__main__":
    main()
