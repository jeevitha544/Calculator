# python calculator

 
operator = input("enter an operator(+ - * /):  ")
num1 = float(input("Enter First number: "))
num2 = float(input("Enter Second number: "))


if operator =="+":
    result = num1+num2
    print(round(result, 2))
elif operator =="-":
    result = num1-num2
    print(round(result, 2))
elif operator =="*":
    result = num1*num2
    print(round(result, 2))
elif operator =="/": 
    result = num1/num2
    print(round(result, 2))
else:
    print(f"{operator} is not valid operator")

