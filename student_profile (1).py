# Name: Your Name
# Roll No: Your Roll Number
# Course: BCA
# Semester: 1st
# Subject: Problem Solving with Python
# Assignment: Unit-1 Mini Project
# Title: Student Profile Console App
# Date: 13-Nov-2025

print("Welcome to the Student Profile Console App!")
print("This program helps you create your student profile using Python basics.\n")

# ---------------------------
# Task 2: Input & Variables
# ---------------------------
name = input("Enter your full name: ")
roll_no = input("Enter your roll number: ")
program = input("Enter your program (like BCA): ")
university = input("Enter your university name: ")
city = input("Enter your city: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

print("\nThanks! Data saved successfully.\n")

# ---------------------------
# Task 3: Operators Demonstration
# ---------------------------
print("Let's try some Python operators!")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Arithmetic operators
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Modulus:", num1 % num2)
print("Exponent:", num1 ** num2)
print("Floor Division:", num1 // num2)

# Assignment operators
x = num1
x += num2
print("After x += num2:", x)

x -= num2
print("After x -= num2:", x)

# Comparison operators
print("num1 == num2:", num1 == num2)
print("num1 != num2:", num1 != num2)
print("num1 > num2:", num1 > num2)
print("num1 < num2:", num1 < num2)

# Logical operators
print("Both positive:", num1 > 0 and num2 > 0)
print("At least one positive:", num1 > 0 or num2 > 0)
print("Not both positive:", not(num1 > 0 and num2 > 0))

# Identity operators
print("num1 is num2:", num1 is num2)
print("num1 is not num2:", num1 is not num2)

# Membership operators
print("'a' in 'apple':", 'a' in 'apple')
print("'z' not in 'apple':", 'z' not in 'apple')

# ---------------------------
# Task 4: Strings & Formatting
# ---------------------------
greeting = f"Hello, {name}! Welcome to {university}."
print("\n" + greeting)

# Escape characters
print("Your hobby is:\n\t", hobby)

# String methods
print("Name in upper case:", name.upper())
print("Name in lower case:", name.lower())
print("Name in title case:", name.title())
print("Name length:", len(name))
print("Replace spaces with '-':", name.replace(" ", "-"))

# ---------------------------
# Task 5: Final Output
# ---------------------------
print("\n----------------------------------------")
print("           STUDENT PROFILE SYSTEM       ")
print("----------------------------------------")
print("Name:           ", name)
print("Roll No:        ", roll_no)
print("Course:         ", program)
print("University:     ", university)
print("City:           ", city)
print("Age:            ", age)
print("Hobby:          ", hobby)
print("----------------------------------------")
print("Welcome to Python Programming!")

# ---------------------------
# Task 6: Bonus Task (File Save)
# ---------------------------
save = input("\nDo you want to save your profile? (yes/no): ")

if save.lower() == "yes":
    file = open("student_profile.txt", "w")
    file.write("STUDENT PROFILE\n")
    file.write("----------------------------\n")
    file.write(f"Name: {name}\n")
    file.write(f"Roll No: {roll_no}\n")
    file.write(f"Course: {program}\n")
    file.write(f"University: {university}\n")
    file.write(f"City: {city}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Hobby: {hobby}\n")
    file.write("----------------------------\n")
    file.close()
    print("Profile saved to student_profile.txt")
else:
    print("Profile not saved.")
