# ===============================
# Student Grades - Exercise
# ===============================

students = {
    "Ali": 14,
    "Sarra": 17,
    "Omar": 12,
}


def add_student():
    """Add a new student"""
    # 👉 TODO: add the student if not already in the dictionary
    
    name = input("Enter name: ")
    grade=float(input("Enter grade "))
    students[name]=grade




def update_grade():
    """Update an existing student's grade"""
    # 👉 TODO: update grade only if the student exists
    namee = input("Enter name : ")
    if namee in students:
        a=float(input("entre a new grade : "))
        students.update({namee: a})
    else:
        print("name not found")



def remove_student():
    """Remove a student"""
    # 👉 TODO: delete student if they exist
    namee = input("Enter name : ")
    if namee in students:
        students.pop(namee)


    else:
        print("name not found")


    


def display_students():
    """Display all students and their grades"""
    # 👉 TODO: print all students and their grades
    print(students)


def class_average():
    """Calculate and display the average grade"""
    # TOdo: compute the average using sum() and len()
    total_sum = sum(students.values())
    classavg = total_sum/len(students)
    print(classavg)
    


def best_student():
    """Find and display the student with the highest grade"""
    max_key = max(students,key=students.get)
    max_value =students[max_key]
    print("The student with the highest grade is: ", max_key,"with grade: ",max_value)




def worst_student():
    """Find and display the student with the lowest grade"""
    min_key = min(students,key=students.get)
    min_value =students[min_key]
    print("The student with the lowest grade is: ", min_key,"with grade: ",min_value)

worst_student()
display_students()
# ===============================
# TEST SECTION
# ===============================
"""
display_students()
add_student()
display_students()
update_grade()

"""





"""
update_grade("Ali", 16)
remove_student("Omar")
display_students()
class_average()
best_student()
worst_student()
"""