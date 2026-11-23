import add
import subtract
import mul
import div
import operations

a=int(input("enter first number:"))

b=int(input("enter second number:"))

print("1.Addition")
print("2.Substraction")
print("3.Multiplication")
print("4.Division")

ch=int(input("enter yuor choice :"))

if ch==1:
    print("Addition:",add.add(a,b))
    
elif ch==2:
    print("Substraction:",subtract.subtract(a,b))
    
elif ch==3:
    print("Multiplication:",mul.mul(a,b))
    
elif ch==4:
    print("Division:",div.div(a,b))
    
else :
    print("invalid choice")