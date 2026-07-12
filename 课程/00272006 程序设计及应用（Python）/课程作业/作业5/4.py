import random
t=[]
x=[]
y=[]
for i in range(1,21):
    a=random.randint(0,101)
    i+=1
    t.append(a)
for i in t:
    if i%2==0:
        x.append(i)
    else:
        y.append(i)
y.sort()
x.sort()
y.extend(x)
print(y)
print('奇数有{}个'.format(len(y)))
print('偶数有{}个'.format(len(x)))