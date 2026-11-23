def Checkage(age):
    if age < 0:
        raise ValueError("Age can't be negative ")
    return age

try:
    Checkage(-5)
except ValueError as e:
    print("error:",e)
finally :
    print("program executed")