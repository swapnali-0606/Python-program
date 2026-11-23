class AgeInvalidException(Exception):
    pass

try:
    
    age=int(input("enter a age:"))
    if age <18:
        raise AgeInvalidException("age is less than 18")
    else:
        print("age is greater than 18")


    
except AgeInvalidException as e:
    print("error :",e)

finally:
    print("program executed")