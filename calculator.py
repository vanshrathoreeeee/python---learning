name = input("What is your name? ")
print(f"Hey, {name}")
print("Welcome to the calculator")
input()
input("Are you ready to calculate any number")
input()
input("Let's start with the calculation")   
a = float(input("enter first number ="))
b = float(input("enter second number = "))
operator = input("enter operator (+,-,*,/): ")
if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif operator == "/":
    result = a / b

print("The result is: ")
print(f"{result : ,.2f}")

  

