"""
=====================================================
DOMAIN 6 – LESSON 1 : SYSTEM & FILE OPERATIONS
=====================================================

MODULES STUDIED:
- io        : File input/output
- os        : Interaction with operating system
- os.path   : File and directory path management
- sys       : Python runtime & command-line arguments

-----------------------------------------------------
COURSE RÉSUMÉ
-----------------------------------------------------

1) io MODULE
- Used for file input/output
- open() is used to read/write files
Example:
    file = open("data.txt", "r")
    content = file.read()
    file.close()

2) os MODULE
- Used to interact with the operating system
- Manage files and directories

Important functions:
    os.getcwd()     -> get current directory
    os.listdir()   -> list files/folders
    os.mkdir()     -> create directory
    os.remove()    -> delete file

3) os.path MODULE
- Used to work with file paths safely
- Avoid OS path problems (/ vs \)

Important functions:
    os.path.exists(path)
    os.path.isfile(path)
    os.path.isdir(path)
    os.path.join(path1, path2)

4) sys MODULE
- Used to interact with Python runtime
- Handles command-line arguments

Important functions:
    sys.argv
    sys.exit()
    sys.version

-----------------------------------------------------
END OF COURSE RÉSUMÉ
-----------------------------------------------------
"""

# =====================================================
# IMPORTS
# =====================================================
import os
import os.path
import sys


# =====================================================
# EXERCISE 1 – CURRENT WORKING DIRECTORY
# =====================================================
"""
PROBLEM:
Write a function that prints the current working directory.

HINT:
Use os.getcwd()
"""

def exercise_1():
    print(os.getcwd())

    pass
    # STUDENT CODE ENDS HERE


# =====================================================
# EXERCISE 2 – LIST DIRECTORY CONTENTS
# =====================================================
"""
PROBLEM:
Write a function that prints all files and folders
in the current directory.

HINT:
Use os.listdir()
"""

def exercise_2():
    # STUDENT CODE STARTS HERE
    print(os.listdir())


    pass
    # STUDENT CODE ENDS HERE


# =====================================================
# EXERCISE 3 – CHECK FILE EXISTENCE
# =====================================================
"""
PROBLEM:
Write a function that checks if a file named
"data.txt" exists in the current directory.

Print:
- "File found" if it exists
- "File not found" if it does not exist

HINT:
Use os.path.exists()
"""

def exercise_3():
    # STUDENT CODE STARTS HERE
    if (os.path.exists("data.txt")):
        print("File found")
    else:
        print("File not found")
    pass 
    # STUDENT CODE ENDS HERE
    



# =====================================================
# EXERCISE 4 – SAFE PATH CREATION
# =====================================================
"""
PROBLEM:
Create a path that joins:
- Folder name: "students"
- File name: "grades.txt"

Print the resulting path.

HINT:
Use os.path.join()
"""

def exercise_4():
    # STUDENT CODE STARTS HERE
    print(os.path.join("students" ,  "grades.txt"))
    pass
    # STUDENT CODE ENDS HERE


# =====================================================
# EXERCISE 5 – COMMAND-LINE ARGUMENTS
# =====================================================
"""
PROBLEM:
Write a function that prints all command-line arguments
used to run this script.

HINT:
Use sys.argv
"""

def exercise_5():
    # STUDENT CODE STARTS HERE
    print(sys.argv)
    pass
    # STUDENT CODE ENDS HERE


# =====================================================
# EXERCISE 6 – EXIT PROGRAM
# =====================================================
"""
PROBLEM:
Write a function that:
1. Prints "Program stopped"
2. Exits the program immediately

HINT:
Use sys.exit()
"""

def exercise_6():
    # STUDENT CODE STARTS HERE
    print("Program stopped")
    sys.exit()
    pass
    # STUDENT CODE ENDS HERE


# =====================================================
# OPTIONAL – TEACHER TEST AREA
# (Uncomment to test student answers)
# =====================================================
#steal a brainrott<<<<<<<<<<<<<<<<<<<<<<<<<<<
#adopt me <<<<<
#67 WHAT IS THIS DIDDY BLUD DOING ON THE CALCULATOR
#IS BLUD EINSTEIN

exercise_1()
exercise_2()
exercise_3()
exercise_4()
exercise_5()
exercise_6()