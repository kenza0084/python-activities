"""
========================================
DEBUGGING & ERROR HANDLING ACTIVITY
========================================

Instructions for students:
- Each function contains ONE error
- Identify the type of error:
  Syntax / Runtime / Logic / Exception handling
- Fix the error
- Do NOT rewrite the whole function
- Test each function after fixing it
"""

# ------------------------------------------------
# PART 1 — SYNTAX ERRORS
# ------------------------------------------------

def greet_student():
    print("Hello student")


def show_numbers():
    for i in range(5):
        print(i)


# ------------------------------------------------
# PART 2 — RUNTIME ERRORS
# ------------------------------------------------

def divide_numbers():
    a = 10
    b = 6
    return a / b
resultat =divide_numbers()
print(resultat)

def convert_to_int():
    number = int("5")
    return number
resultat1=convert_to_int()
print(resultat1)


def get_third_item():
    items = ["apple", "banana","orange"]
    return items[2]
resultat2=get_third_item()
print(resultat2)


# ------------------------------------------------
# PART 3 — LOGIC ERRORS
# ------------------------------------------------

def is_even(number):
    if number % 2 == 1:
        return False
    
    return True

resultat3 = is_even(7)
print(resultat3) 

resultat4 = is_even(8)
print(resultat4)


def calculate_average(a, b):
    return (a + b)/ 2


resultat5 = calculate_average(4,9)
print(resultat5)


def get_max(a, b):
    if a < b:
        return a
    return b
resultat5=get_max(7,3)
print(resultat5)

# ------------------------------------------------
# PART 4 — EXCEPTION HANDLING
# ------------------------------------------------

def safe_division(x, y):
    try:
        x/y
    except:
     print("it can not divided")
safe_division(5,0)
    


def read_number():
    try:
        num = int(input("Enter a number: "))
        print(10 / num)
    except:
       print("Error occurred")



def open_file():
    try:
        file = open("data.txt")
        content = file.read()
        print(content)
        file.close()
    except:
        print("file not found")
open_file()

# ------------------------------------------------
# PART 5 — RAISE CUSTOM EXCEPTIONS
# ------------------------------------------------

def set_age(age):
    print("Age set to:", age)


def set_password(password):
    print("Password accepted")


# ------------------------------------------------
# FINAL CHALLENGE — MULTIPLE BUGS
# ------------------------------------------------

def calculator(a, b, operation):
    if operation == "+":
        return a - b
    elif operation == "/":
        return a / b
    else:
        print("Operation done")
