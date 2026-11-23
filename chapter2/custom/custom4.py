class EvenOddException(Exception):
    pass

def CheckNumber(Number):
    if Number%2==0:
        raise EvenOddException("number is even")
    else :
        print("number is odd")
        
try :
    CheckNumber(3) 

except EvenOddException as e:
    print("error:",e)
    
finally:
    print("code executed")