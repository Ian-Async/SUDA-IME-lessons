for i in range(100,1000):
    a=i%10
    b=i//10%10
    c=i//100
    if a>b>c:
        print(i)