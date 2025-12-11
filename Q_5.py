# Simple Calculator

a,b =input("Enter two numbers: ").split()
a = int(a)
b = int(b)
Op = input("Choose operator: ")
if(Op == "+"):
    print(a,"+",b,"=",a+b)
elif(Op == "-"):
    print(a,"-",b,"=",a-b)
elif(Op == "*"):
    print(a,"*",b,"=",a*b)
else:
    print(a,"/",b,"=",a/b)