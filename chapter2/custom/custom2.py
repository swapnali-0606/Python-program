class AgeInvalidException(Exception):
    pass

def checkage(age):
    if age<0:
        raise AgeInvalidException("age can't be negative")
    else :
        print("age is positive")
    return age
try :
    checkage(5)
    
except AgeInvalidException as e:
    print("error:",e)
    
finally:
    print("code executed")