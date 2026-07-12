for a in range(1,21):
    b=25-(7*a)/4
    c=75+(3*a)/4
    if (b*10)%10!=0:
        continue
    elif b>0:
        print(a,b,c)