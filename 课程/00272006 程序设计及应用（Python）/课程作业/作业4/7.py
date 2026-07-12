a=int(input("输入一个自然数："))
while a!=1:
    if a%2==0:
        a=a//2
    else:
        a=a*3+1
    print(a)