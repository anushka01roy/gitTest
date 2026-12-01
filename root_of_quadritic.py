import math
a=int(input("enter a"))
b=int(input("enter b"))
c=int(input("enter c"))
d=b**2-4*a*c
if d>=0:
    root1=(-b+math.sqrt(d))/(2*a)
    root2=(-b-math.sqrt(d))/(2*a)
    print("root",root1)
    print("root",root2)
else:
    print("img")
