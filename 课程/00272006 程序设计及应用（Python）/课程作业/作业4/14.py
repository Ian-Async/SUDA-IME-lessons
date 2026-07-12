a=int(input("输入行数："))
for i in range(1,a+1):
    for j in range(1,a-i+1):
        print(" ", end="")
    for j in range(a-i+1,a+1):
        print("*",end="")
    print("",end="\n")