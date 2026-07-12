x=int(input("输入一个正整数："))
if ((x**0.5)//1)**2==x:
    print("{}是平方数".format(x))
else:
    print("{}不是平方数".format(x))