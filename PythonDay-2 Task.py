
#Bitwise Operators 
# (&)
a=10                 # 10 in binary = 1010
b=6                  # 6 in binary =  0110
print(a&b) 

# (|)
x=12                 #12 in binary = 1100
y=5                  #5 in binary =  0101
print(x|y)

#(~)
num=8                # 8 in binary = 000010000
print(~num)

#(^)
a=15                 # 15 in binary = 1111
b=9                  # 9 in binary = 1001
print(a^b)

#(leftshift (<<) by 2)
num=7
print(num<<2)

#(rightshift (>>)) by 1)
num= 20
print(num>>1)

#Replication
a="hii"
print(a*4)

b="python"
print(b*3)

#concatination
a="super"
b="man"
print(a+b)

a="hello"
b=" "
c="world"
print(a+b+c)

#user inputs for replication
a=input("enter a name")
print(a*5)

#user inputs for concatination
a=input("enter a name")
b=input("enter another name")
print(a+b)

#Take a name from user input and print its data type
name = input("Enter your name: ")
print(type(name))

#Take age from user input and convert it into integer
age = int(input("Enter your age: "))
print(age, type(age))

#Take two numbers from user input and print their sum
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum =", a + b)

#Take two marks from user input and print their average
m1 = float(input("Enter marks 1: "))
m2 = float(input("Enter marks 2: "))
avg = (m1 + m2) / 2
print("Average =", avg)

#Take two numbers from user input and print
3*a*2 + b - 2.
a = int(input("Enter a: "))
b = int(input("Enter b: "))
result = 3*a*2 + b - 2
print("Result =", result)

#Take a number from user input and print its data type before and after type casting
num = input("Enter a number: ")
print("Before:", type(num))
num = int(num)
print("After:", type(num))

#Unit Digit Tasks:-
#Take a number as string input and print the last digit
num = input("Enter number: ")
print("Last digit:", num[-1])

#Take a number and print the unit digit using % operator
num = int(input("Enter number: "))
print("Unit digit:", num % 10)

#Take a number and remove the last digit using // operator
num = int(input("Enter number: "))
print("After removing last digit:", num // 10)

#Take a number and print the second last digit
num = int(input("Enter number: "))
print("Second last digit:", (num // 10) % 10)

#Take a 5 digit number and print its last digit
num = int(input("Enter 5-digit number: "))
print("Last digit:", num % 10)

#If Statement Tasks:-
#Create a program that checks if 10 ≥ 5 and prints a message
if 10 >= 5:
    print("10 is greater than or equal to 5")

#Take a number from user input and check if it is greater than 50
num = int(input("Enter number: "))
if num > 50:
    print("Greater than 50")

#Take age from user input and check if age ≥ 18
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible")

#Take a number and check if it is greater than 100
num = int(input("Enter number: "))
if num > 100:
    print("Greater than 100")

#Take a number and check if number ≥ 0
num = int(input("Enter number: "))
if num >= 0:
    print("Greater than zero")

#If-Else Tasks:-
#Take a number and check if it is even or odd
num = int(input("Enter number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

#Take marks from user input and check if pass or fail (pass ≥ 35)
marks = int(input("Enter marks: "))
if marks >= 35:
    print("Pass")
else:
    print("Fail")

#Take a number and check if it is positive or negative
num = int(input("Enter number: "))
if num >= 0:
    print("Positive")
else:
    print("Negative")

#Take a number and check if it is greater than 10 or not
num = int(input("Enter number: "))
if num > 10:
    print("Greater than 10")
else:
    print("Not greater than 10")

#Nested If Tasks:-
#Create a program for job eligibility
age = int(input("Enter age: "))
height = int(input("Enter height: "))
weight = int(input("Enter weight: "))

if age >= 18:
    if height >= 160:
        if weight >= 60:
            print("Selected")
        else:
            print("Rejected")
    else:
        print("Rejected")
else:
    print("Rejected")

#Create a college admission program
marks = int(input("Enter marks: "))
age = int(input("Enter age: "))

if marks >= 60:
    if age >= 17:
        print("Admission granted")
    else:
        print("Rejected")
else:
    print("Rejected")

#Create a sports selection program
age = int(input("Enter age: "))
height = int(input("Enter height: "))
weight = int(input("Enter weight: "))

if age >= 16:
    if height >= 150:
        if weight >= 50:
            print("Selected")
        else:
            print("Rejected")
    else:
        print("Rejected")
else:
    print("Rejected")

#Match Statement Tasks:-
#Take a number (1-7) and print day name using match
day = int(input("Enter number (1-7): "))

match day:
    case 1:
         print("Monday")
    case 2: 
        print("Tuesday")
    case 3:
         print("Wednesday")
    case 4: 
        print("Thursday")
    case 5: 
        print("Friday")
    case 6: 
        print("Saturday")
    case 7:
         print("Sunday")

#Take a number (1-3) and print:
#1 → Red
#2 → Blue
#3 → Green
num = int(input("Enter number (1-3): "))

match num:
    case 1: 
        print("Red")
    case 2:
         print("Blue")
    case 3: 
        print("Green")

#Take a number (1-4) and print:
#1 → Apple
#2 → Mango
#3 → Orange
#4 → Banana
num = int(input("Enter number (1-4): "))

match num:
    case 1:
         print("Apple")
    case 2: 
        print("Mango")
    case 3: 
        print("Orange")
    case 4: 
        print("Banana")