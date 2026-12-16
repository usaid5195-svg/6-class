
#1. Print your name, father's name and date of birth using escape sequences
print("Name:\tAhmed Ansari")
print("Father Name:\tYour Father's Name")
print("Date of Birth:\tYour Date of Birth")

#2. Write a small bio using variables
name = "Ahmed Ansari"
age = 17
city = "Karachi"
education = "Computer Science"
hobby = "Learning Python"

print("My Name is", name)
print("My Age is", age)
print("My City is", city)
print("My Education is", education)
print("My Hobby is", hobby)

#3. Use all Python operators
a = 10
b = 3

# Arithmetic Operators
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

# Comparison Operators
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

# Assignment Operators
x = 10
x += 5
print(x)
x -= 2
print(x)
x *= 2
print(x)
x /= 2
print(x)

# Logical Operators
print(a > 5 and b < 5)
print(a > 15 or b < 5)
print(not(a > b))


#4. Calculate percentage
english = 80
islamiat = 75
maths = 90

total_marks = 300

obtained_marks = english + islamiat + maths

percentage = (obtained_marks / total_marks) * 100

print("Obtained Marks:", obtained_marks)
print("Total Marks:", total_marks)
print("Percentage:", percentage, "%")

#Part 2 – Conditional Statements
#1. Employee bonus (5%)
salary = float(input("Enter your salary: "))
years = int(input("Enter years of service: "))

if years > 5:
    bonus = salary * 5 / 100
else:
    bonus = 0

print("Net Bonus Amount:", bonus)

#2. Voting eligibility
age = int(input("Enter your age: "))

if age > 17:
    print("Eligible for voting")
else:
    print("Not eligible for voting")

#3. Even or odd
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

#4. Divisible by 7
num = int(input("Enter a number: "))

if num % 7 == 0:
    print("Divisible by 7")
else:
    print("Not divisible by 7")

#5. Multiple of five
num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Hello")
else:
    print("Bye")

#6. Electricity bill
units = int(input("Enter electricity units: "))

if units <= 100:
    bill = 0
elif units <= 300:
    bill = (units - 100) * 5
else:
    bill = (200 * 5) + (units - 300) * 10

print("Electricity Bill: Rs.", bill)

#7. Display last digit of a number
num = int(input("Enter a number: "))

last_digit = abs(num) % 10

print("Last Digit:", last_digit)

#8. Square or rectangle
length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))

if length == breadth:
    print("It is a Square")
else:
    print("It is a Rectangle")

#9. Greatest among two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Greatest number:", a)
elif b > a:
    print("Greatest number:", b)
else:
    print("Both numbers are equal")

#10. Shop discount (10%)
quantity = int(input("Enter quantity: "))

price = 100

total = quantity * price

if total > 1000:
    discount = total * 10 / 100
else:
    discount = 0

final_cost = total - discount

print("Total Cost:", total)
print("Discount:", discount)
print("Final Cost:", final_cost)

#11. Grading system
marks = int(input("Enter your marks: "))

if marks < 25:
    print("Grade F")
elif marks < 45:
    print("Grade E")
elif marks < 50:
    print("Grade D")
elif marks < 60:
    print("Grade C")
elif marks <= 80:
    print("Grade B")
else:
    print("Grade A")

#12. Oldest and youngest among three people
age1 = int(input("Enter first person's age: "))
age2 = int(input("Enter second person's age: "))
age3 = int(input("Enter third person's age: "))

oldest = max(age1, age2, age3)
youngest = min(age1, age2, age3)

print("Oldest Age:", oldest)
print("Youngest Age:", youngest)

#13. Attendance eligibility (75%)
total_classes = int(input("Enter total classes: "))
attended = int(input("Enter attended classes: "))

percentage = (attended / total_classes) * 100

print("Attendance Percentage:", percentage)

if percentage >= 75:
    print("Allowed to sit in exam")
else:
    print("Not allowed to sit in exam")

#14. Attendance with medical cause
total_classes = int(input("Enter total classes: "))
attended = int(input("Enter attended classes: "))

medical = input("Do you have medical cause? (Y/N): ")

percentage = (attended / total_classes) * 100

print("Attendance Percentage:", percentage)

if percentage >= 75 or medical.upper() == "Y":
    print("Allowed to sit in exam")
else:
    print("Not allowed to sit in exam")

#15. Leap year
year = int(input("Enter year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")

#16. Employee place of service
age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
marital = input("Enter marital status (Y/N): ").upper()

if gender == "F":
    print("Employee will work in Urban Areas")

elif gender == "M" and 20 <= age <= 40:
    print("Employee can work anywhere")

elif gender == "M" and 40 < age <= 60:
    print("Employee will work in Urban Areas")

else:
    print("ERROR")
