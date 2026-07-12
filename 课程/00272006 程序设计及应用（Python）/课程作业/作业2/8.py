x,y=eval(input('输入年份和月份：'))
a=int(x)
b=int(y)
if a%400==0:
    i=1
elif a%100==0:
    i=0
elif a%4==0:
    i=1
else:
    i=0
if i==1 and b==2:
    print('29天')
elif i==0 and b==2:
    print('28天')
elif b in [1,3,5,7,8,10,12]:
    print('31天')
elif b in [4,6,9,11]:
    print('30天')