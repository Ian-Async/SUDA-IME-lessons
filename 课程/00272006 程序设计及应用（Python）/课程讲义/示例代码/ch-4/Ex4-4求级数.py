x=float(input("x="))
t=x
y=0
n=1
while t>1e-10:
   y+=t
   n+=1
   t*=x/n
print(y)
