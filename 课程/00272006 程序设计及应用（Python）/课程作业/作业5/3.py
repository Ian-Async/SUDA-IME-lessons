x=[]
y=[]
a=eval(input('请输入一个列表：'))
for i in a:
    if i%2==0:
        x.append(i)
    else:
        y.append(i)
y.sort()
x.sort()
y.extend(x)
print(y)