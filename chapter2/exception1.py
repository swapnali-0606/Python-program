
try:
    num=int(input("enter a number:"))
    result=10/num
    print(result)
except ZeroDivisionError:
    print("you connot divide by zero")
except ValueError:
    print("invalid input")
finally:
    print("program executed")