class PassFailException(Exception):
    pass
try :
    Marks=int(input("enter marks :"))
    if Marks<35:
        raise PassFailException("fail")
    else:
        print("pass")
except PassFailException as e:
    print("error:",e)

finally :
    print("code executed")
        