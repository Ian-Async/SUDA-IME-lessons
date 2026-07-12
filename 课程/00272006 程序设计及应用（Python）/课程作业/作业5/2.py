a=[]
while True:
    x=input('请输入一个分数：')
    a.append(float(x))
    while True:
        b=input('要继续输入吗？（yes/no）')
        break
    if b=='no':
        break

c=sum(a)/len(a)
print(c)