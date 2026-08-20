# STUDENT INFORMATION
name = "Hammad Ashraf"
age = 20
city = "Karachi"

print("My name is" , name)
print("I'm", age , "years old")
print("I'm from" , city)


# DATA TYPES
typeStr = "Hammad Ashraf"
typeInteger = 2026
typeFloat = 2025.26
typeBoolean = True

print(type(typeStr))
print(type(typeInteger))
print(type(typeFloat))
print(type(typeBoolean))


# ARITHMETIC OPERATORS
num1 = 89
num2 = 20

addition = num1 + num2
print(addition)

subtraction = num1 - num2
print(subtraction)

multiplication = num1 * num2
print(multiplication)

division = num1 / num2
print(division)

modulus = num1 % num2
print(modulus)

power = num1 ** num2
print(power)


# STUDENT MARKS CALCULATOR
engMarks = 83
phyMarks = 98
chemMarks = 44

totalMarks = engMarks + phyMarks + chemMarks
average = totalMarks / 3

print("Total Marks :" , totalMarks)
print("Average :" , average)


# SHOPPING BILL
productOnePrice = 599 
productOneQuantity = 2

productTwoPrice = 299 
productTwoQuantity = 7

productThreePrice = 1999
productThreeQuantity = 3

totalBill = (productOnePrice * productOneQuantity) + (productTwoPrice * productTwoQuantity) + (productThreePrice * productThreeQuantity)
print("Total bill is :" , totalBill)


# RECTANGLE AREA
length = 1000
width = 500
area = length * width
perimeter = 2 * (length+width)

print("Area is :", area)
print("Perimeter is :", perimeter)


# TIME CONVERTOR
minutes = 250
hours = minutes // 60
remainingMinutes = minutes % 60

print("Hours is :" , hours)
print("Remaining Minutes is :" , remainingMinutes)


# STUDENT ELIGIBILITY
marks = 65
attendance = 80

eligibility = marks >= 50 and attendance >= 75
print("Student is :", eligibility)


# LOGICAL OPERATORS
a = True
b = False

results = a and b
print(results)

results = a or b
print(results)

results = not a
print(results)

results = not b
print(results)


# FINAL CHALLENGE STUDENT REPORT
studentName = 'Hammad Ashraf'
studentAge = 20

marks1 = 76
marks2 = 94
marks3 = 13

stuAttendence = 78

total_Marks = marks1 + marks2 + marks3
average_Marks = total_Marks / 3

print('Student Name :' ,studentName)
print('Student Age :' ,studentAge)
print('Attendence :' ,attendance)
print('Total Marks :' ,total_Marks)
print('Average Marks :' ,average_Marks)

eligibilty = average_Marks >= 50 and stuAttendence >= 65
print('Eligiblity ' ,eligibility)



