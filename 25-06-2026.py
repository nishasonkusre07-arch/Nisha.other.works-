
# Basic programs

# store and print name,age,and city
'''
name="Nisha"
age=17
city="surat"

print(name)
print(age)
print(city)
'''

# Take user input and display formatted output
'''
name=input("Enter your name :")
age=input("Enter your age :")
city=input("Enter your city :")

print(f"my name is {name}, i am {age}, and i am from {city}.")

'''

# swap two variables
'''
x = 10
y = 20
x,y = y,x
print("x =",x)
print("y =",y)
'''

# find square and cube of a number
'''
x = 10

x *= x

print("square =",x)

y = 20
y = y**3

print("cube =",y)
'''
#convert temprature (celsius - Fahrenheit)
'''
celsius = float(input("Enter a value :"))
fahrenheit = (celsius * 9/5)+32

print("Fahrenheit =", fahrenheit)
'''
#2.Arithmetic Operators

# simple calculator(+,-,*,/)
'''
a = 10
b = 20

print("addition:",a + b)
print("substraction:", a - b)
print("multiplication:",a * b)
print("division:",a / b)
'''
# find remainder using %
'''
a = 10
b = 20

mod = a%b

print("modulas =",mod)
'''

# calculate area of rectangle/circle
'''
a = float(input("Enter a length/rediousl:"))
b = float(input("Enter a wight :"))

rec_area = a*b
print("rectangle area is =",rec_area)

cir_area = 3.14*a
print("circle area is = ",cir_area)
'''

# calculate simple interest
'''
p = float(input("Enter a principle amount :"))
r = float(input("Enter a rate amount :"))
t = float(input("Enter a time:"))

SI = p*r*t/100

print("simple interest is = ", SI)
'''

# 3. comparison Operators

#check grater number between two input
'''
num1 = int(input("Enter a num1 :"))
num2 = int(input("Enter a num2 :"))

print(num1>num2)
'''

# check if number is equal or not
'''
a = 50
b = 50

print(a==b)
'''

# voting eligibility (age >= 17)
'''
age = int(input("Enter your age :"))

print(age>=17)
'''

# find largest of 3 numbers
'''
a = 10
b = 20
c = 30

largest = max(a,b,c)
print("the largest num is =", largest)
'''

# check pass/fail based on marks
'''
marks = int(input("Enter a marks"))

if marks >= 45:
    print("pass")
    
else :
    print("fail")
'''

# 4. Logical Operators

# 1. Check if number is between 1–100
'''
num = int(input("Enter a num:"))
if num>=1 and num<=100:
    print("your number is between 1 to 100.")
else:
    print("your number is not between 1 to 100.")
'''
# 2. Login system (username + password)
'''
user = input("Enter a username :")
pasw = int(input("Enter a password :"))

if user =="admin" and pasw ==1234:
  print("check in")
else:
    print("invalid your password and username")
'''    
# 3. Check leap year (multiple conditions)




#4. Check if number is divisible by 3 AND 5
'''
num=int(input("Enter a num :"))

if num/3 and num/5:
    print("you num is divided by both.")
else:
    print("your num is not divided by both")
'''

#5. Validate input (age > 18 AND city == "Surat")
'''
age = int(input("Enter your age :"))
city = input("Enter your city :")

if age>18 and city=="surat":
     print("valid data")
else:
    print("Unvalid data")
'''

#  5. Assignment Operators

#1. Increment and decrement a number
'''
num1 = int(input("Enter a num1"))
num2 = int(input("Enter a num2"))

num1+=num2

print("num is =", num1)

num2-=num1

print("num2 is =", num2)
'''
# 2. Use +=, -=, *= in calculations
'''
num=int(input("Enter your number:"))

num+=num

print(num)

num*=num

print(num)

num-=num

print(num)
'''
#3. Create running total (add numbers step by step)
'''
num=int(input("Enter a num:"))

num+=num
num+=num
num+=num
num+=num
num+=num

print(num)
'''
#4. Salary increment calculation
'''
salary=int(input("Enter your salary :"))
increment=float(input("Enter a increment salary:"))

new_salary=salary+(salary*(increment/100))

print("new salary =",new_salary)
'''

#5. Discount calculation using assignment operators
'''
price = int(input("Enter your price :"))

dis_price=float(input("Enter your disscount price :"))

total_price=price-price*(dis_price/100)

print("total_price is= ",total_price)
'''

#7. Mixed Practice

#1. Student marks → calculate total & average
'''
marks1 = int(input("Enter a marks1 :"))
marks2 = int(input("Enter a marks2 :"))
marks3 = int(input("Enter a marks3 :"))

total = marks1+marks2+marks3
average = total/3

print("Total =", total)
print("average =",average)
'''

#2. Bill generator (price + tax)
'''
price1 = float(input("Enter a first thing price :"))
price2 = float(input("Enter a second thing price :"))
price3 = float(input("Enter a third thing price :"))
tax = float(input("Enter a tax :"))

total_price=price1+price2+price3
tax = total_price*(tax/100)

bill_price = total_price+tax

print("bill price is = ", bill_price)
'''

#3. Age calculator (current year - birth year)
'''
current_year = float(input("Enter a year :"))
birth_year = float(input("Enter your birth year :"))

age = current_year-birth_year

print(f"you are{age} years old!")
'''

#4. Even/Odd + positive/negative check
'''
num = int(input("Enter a number :"))

if num%2 == 0:
    print("Even")
else:
    print("Odd")

if num>0:
    print("positive")
else:
    print("negative")
'''

#5. Mini calculator with all operators 

num1=int(input("Enter a num1 :"))
num2=int(input("Enter a num2 :"))
operator = input("Enter operator (+,-,*,/,%) ;")

match operator:
    case"+":
        print("Addition =", num1+num2)
    case"-":
        print("Substraction =", num1-num2)
    case"*":
        print("Multiplication =", num1*num2)  
    case"/":
        print("Division =", num1/num2)
    case"%":
        print("Modulus =", num1%num2)
    case _: 
        print("Invalid operator")

    





















































