# Python Calculator

 
try: 
    operator = input("Enter an Operator(+ - * /): ")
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
        if num2 !=0:
            result = num1/num2
            print(round(result, 2))
        else:
            raise ZeroDivisionError
    else: 
        raise ValueError

except ValueError:
    print("Error:✖️ Invalid Operator...Please enter Valid Operator..")

except ZeroDivisionError:
    print("Error: ✖️ Division By Zero is not allowed..")

 