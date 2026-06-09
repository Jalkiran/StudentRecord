students=[]

#---CALCULATE GRADE---
def calculate_grade(marks):
    if marks>=85:
        return 'A'
    elif marks<85 and marks>=75:
        return 'B'
    elif marks<75 and marks>=65:
        return 'C'
    elif marks<65 and marks>=55:
        return 'D'
    elif marks<55 and marks>=44:
        return 'E'
    else:
        return 'F'
    
#----ADD STUDENT---
def add_student():
    name=input("Enter name:")
    try:
        marks=float(input("Marks(0-100):"))
        grade=calculate_grade(marks)

        students.append({"name":name,"marks":marks,"grade":grade})
        print(f"{name} added")
    except ValueError:
        print("Error:Marks should be in number")
    
#----SHOW ALL----
def show_all():
    print("-----STUDENT RECORDS------\n")
    for student in students:
            print(f"{student}")

#----FIND TOPPER----
def find_topper():
    topper=None
    for student in students:
       if topper is None or student['marks']>topper['marks']:
           topper=student
    print(f"Topper:{topper}")
           
#----SAVE DATA----
def save_to_file():
    try:
        with open("results.txt",'w')as file:
            for student in students:
               file.write(f"{student['name']}\t{student['marks']}\t{student['grade']}\n")
    except FileNotFoundError:
            print("File not found")

#----MAIN FUNCTION----
while True:
    print("\n1. Add Student")
    print("2. Show Student")
    print("3. Find Topper")
    print("4. Save Student")
    print("5. Quit")
    choice = input("Choose: ")
    
    if choice=='1':
        add_student()
    elif choice=='2':
        show_all()
    elif choice=='3':
        find_topper()
    elif choice=='4':
        save_to_file()
    else:
        print("Quit!")
        break


