# Python Calculator

<<<<<<< HEAD
try: 
    operator = input("Enter an operator(+ - * /):  ")
    num1 = float(input("Enter First number: "))
    num2 = float(input("Enter Second number: "))
=======
 
operator = input("enter an operator(+ - * /):  ")
num1 = float(input("Enter First number: "))
num2 = float(input("Enter Second number: "))
>>>>>>> 312ca9c793f583b7f90c32a20d8fd3439ea6c286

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

except ValueError:
    print("Value Error...")

finally:
    print("Finally Code Executed..")