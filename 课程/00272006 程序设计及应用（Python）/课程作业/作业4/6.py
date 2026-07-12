a=1.5
b=0
while abs(a-b)>=1e-10:
    b=a
    a=a-(2*(a**3)-4*(a**2)+3*a-6)/(6*(a**2)-8*a+3)
print(a)