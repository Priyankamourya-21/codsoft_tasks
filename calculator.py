# calculator

# taking input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# taking oprator from user
operator = input("Enter operator(+,-,*,/): ")

# performing calculation
if operator =="+":
    result =num1+num2
    print("result=",result)
elif operator =="-":
    result = num1-num2
    print("result=",result)
elif operator =="*":
    result = num1*num2
    print("result=",result)
elif operator =="/":
    if num2 != 0:
        result = num1/num2
        print("result=",result)
    else:
        print("Error! Divison by zero is not allowed.")

else:
    print("Invalid operation!")
