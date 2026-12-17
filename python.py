
# Strings Assignment
# Python 3

# Step 1: Count Vowels in a String

print("\n--- Question 1 ---")

text = input("Enter a string: ")

count = 0

for char in text:
    if char.lower() in "aeiou":
        count += 1

print("Total vowels:", count)


# Step 2: Count Uppercase, Lowercase, Digits and Spaces

print("\n--- Question 2 ---")

text = input("Enter a string: ")

upper = 0
lower = 0
digits = 0
spaces = 0

for char in text:
    if char.isupper():
        upper += 1
    elif char.islower():
        lower += 1
    elif char.isdigit():
        digits += 1
    elif char.isspace():
        spaces += 1

print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
print("Digits:", digits)
print("Whitespace characters:", spaces)


# Step 3: Exchange First and Last Characters

print("\n--- Question 3 ---")

text = input("Enter a string: ")

if len(text) > 1:
    new_string = text[-1] + text[1:-1] + text[0]
else:
    new_string = text

print("New string:", new_string)


# Step 4: Reverse a String

print("\n--- Question 4 ---")

text = input("Enter a string: ")

new_string = text[::-1]

print("Reverse string:", new_string)


# Step 5: Shift String One Position to Left

print("\n--- Question 5 ---")

text = input("Enter a string: ")

if len(text) > 0:
    new_string = text[1:] + text[0]
else:
    new_string = text

print("New string:", new_string)


# Step 6: Print Initials Without Using split()

print("\n--- Question 6 ---")

name = input("Enter your full name: ")

initials = ""

for i in range(len(name)):
    if i == 0 or name[i - 1] == " ":
        initials += name[i].upper() + ". "

print("Initials:", initials)


# Step 7: Check Palindrome Without reverse()

print("\n--- Question 7 ---")

text = input("Enter a string: ")

reverse = ""

for char in text:
    reverse = char + reverse

if text == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")


# Step 8: Display Given Pattern

print("\n--- Question 8 ---")

text = "SHIFT"

for i in range(len(text) + 1):
    print(text[i:] + text[:i])


# Step 9: Password Validation

print("\n--- Question 9 ---")

password = input("Enter your password: ")

if (len(password) >= 8 and
    any(char.isupper() for char in password) and
    any(char.islower() for char in password) and
    any(char.isdigit() for char in password)):

    print("Valid Password")
else:
    print("Invalid Password")
    print("Password must contain:")
    print("- At least 8 characters")
    print("- One uppercase letter")
    print("- One lowercase letter")
    print("- One digit")
