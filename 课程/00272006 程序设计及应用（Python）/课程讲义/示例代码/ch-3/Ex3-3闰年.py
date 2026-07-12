x=int(input())
if x%400==0:
    Flag=1
elif x%100==0:
    Flag=0
elif x%4==0:
    Flag=1
else:
    Flag=0
if Flag==1:
    print("闰年")
else:
    print("平年")
    
