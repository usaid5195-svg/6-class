
# ==========================================
# Q1. Employee Bonus Calculation
# ==========================================

print("\n===== Q1: Employee Bonus =====")

salary = float(input("Enter your salary: "))
years = int(input("Enter years of service: "))

if years > 5:
    bonus = salary * 5 / 100
else:
    bonus = 0

print("Bonus Amount:", bonus)
print("Net Salary:", salary + bonus)


# ==========================================
# Q2. Voting Eligibility
# ==========================================

print("\n===== Q2: Voting Eligibility =====")

age = int(input("Enter your age: "))

if age > 17:
    print("Eligible for voting")
else:
    print("Not eligible for voting")


# ==========================================
# Q3. Even or Odd Number
# ==========================================

print("\n===== Q3: Even or Odd =====")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# ==========================================
# Q4. Divisible by 7
# ==========================================

print("\n===== Q4: Divisible by 7 =====")

num = int(input("Enter a number: "))

if num % 7 == 0:
    print("Number is divisible by 7")
else:
    print("Number is not divisible by 7")


# ==========================================
# Q5. Multiple of Five
# ==========================================

print("\n===== Q5: Multiple of Five =====")

num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Hello")
else:
    print("Bye")


# ==========================================
# Q6. Electricity Bill Calculation
# ==========================================

print("\n===== Q6: Electricity Bill =====")

units = int(input("Enter electricity units: "))

if units <= 100:
    bill = 0
elif units <= 300:
    bill = (units - 100) * 5
else:
    bill = (200 * 5) + ((units - 300) * 10)

print("Total Electricity Bill: Rs.", bill)


# ==========================================
# Q7. Last Digit of a Number
# ==========================================

print("\n===== Q7: Last Digit =====")

num = int(input("Enter a number: "))

last_digit = abs(num) % 10

print("Last Digit:", last_digit)


# ==========================================
# Q8. Rectangle or Square
# ==========================================

print("\n===== Q8: Square or Rectangle =====")

length = float(input("Enter length: "))
breadth = float(input("Enter breadth: "))

if length == breadth:
    print("It is a Square")
else:
    print("It is a Rectangle")


# ==========================================
# Q9. Greatest Between Two Numbers
# ==========================================

print("\n===== Q9: Greatest Number =====")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Greatest Number:", a)
elif b > a:
    print("Greatest Number:", b)
else:
    print("Both numbers are equal")


# ==========================================
# Q10. Shopping Discount
# ==========================================

print("\n===== Q10: Shopping Discount =====")

quantity = int(input("Enter quantity: "))

price = quantity * 100

if price > 1000:
    discount = price * 10 / 100
else:
    discount = 0

total_cost = price - discount

print("Total Cost:", price)
print("Discount:", discount)
print("Final Amount:", total_cost)


# ==========================================
# Q11. Student Grading System
# ==========================================

print("\n===== Q11: Grading System =====")

marks = float(input("Enter your marks: "))

if marks < 25:
    print("Grade: F")
elif marks < 45:
    print("Grade: E")
elif marks < 50:
    print("Grade: D")
elif marks < 60:
    print("Grade: C")
elif marks <= 80:
    print("Grade: B")
else:
    print("Grade: A")


# ==========================================
# Q12. Attendance Eligibility
# ==========================================

print("\n===== Q12: Attendance Eligibility =====")

held = int(input("Enter number of classes held: "))
attended = int(input("Enter number of classes attended: "))

if held > 0 and 0 <= attended <= held:
    percentage = (attended / held) * 100

    print("Attendance Percentage:", percentage, "%")

    if percentage >= 75:
        print("Allowed to sit in exam")
    else:
        print("Not allowed to sit in exam")
else:
    print("Invalid class details")


# ==========================================
# Q13. Attendance with Medical Cause
# ==========================================

print("\n===== Q13: Medical Cause =====")

held = int(input("Enter number of classes held: "))
attended = int(input("Enter number of classes attended: "))

if held > 0 and 0 <= attended <= held:

    percentage = (attended / held) * 100

    print("Attendance Percentage:", percentage, "%")

    medical = input("Do you have medical cause? (Y/N): ").upper()

    if percentage >= 75 or medical == "Y":
        print("Allowed to sit in exam")
    else:
        print("Not allowed to sit in exam")
else:
    print("Invalid class details")


# ==========================================
# Q14. Leap Year
# ==========================================

print("\n===== Q14: Leap Year =====")

year = int(input("Enter a year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


# ==========================================
# Q15. Employee Place of Service
# ==========================================

print("\n===== Q15: Employee Service =====")

age = int(input("Enter your age: "))
gender = input("Enter gender (M/F): ").upper()
marital = input("Enter marital status (Y/N): ").upper()

if age < 20 or age > 60:
    print("ERROR")

elif gender == "F":
    print("Work in Urban Areas")

elif gender == "M" and 20 <= age <= 40:
    print("Work Anywhere")

elif gender == "M" and 40 < age <= 60:
    print("Work in Urban Areas Only")

else:
    print("Invalid Input")


# ==========================================
# Q16. Oldest and Youngest Among Three People
# ==========================================

print("\n===== Q16: Oldest and Youngest =====")

age1 = int(input("Enter age of first person: "))
age2 = int(input("Enter age of second person: "))
age3 = int(input("Enter age of third person: "))

oldest = max(age1, age2, age3)
youngest = min(age1, age2, age3)

print("Oldest Age:", oldest)
print("Youngest Age:", youngest)


# ==========================================
# Q17. Last Question - Greatest Number
# ==========================================

print("\n===== Q17: Number Comparison =====")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if num1 > num2:
    print("First number is greater")
elif num2 > num1:
    print("Second number is greater")
else:
    print("Both numbers are equal")


# ==========================================
# Assignment Completed
# ==========================================

print("\n===== ALL QUESTIONS COMPLETED =====")
