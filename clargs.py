# command line arguments 

import sys

def add (num1, num2):
    add = num1 + num2
    return add

def sub (num1, num2):
    sub = num1 - num2
    return sub

def mul (num1, num2):
    mul = num1 * num2
    return mul

num1 = int(sys.argv[1])
num2 = int(sys.argv[3])
operation = sys.argv[2]

if operation == "add":
    result = add(num1, num2)
    print(result)
elif operation == "sub":
    result = sub(num1, num2) 
    print(result)
elif operation == "mul":
    result = mul(num1, num2)
    print(result)