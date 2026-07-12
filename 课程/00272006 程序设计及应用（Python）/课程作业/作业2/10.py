a,b,c=eval(input('请输入三角形的三条边：'))
if a<b:
    a,b=b,a
if a<c:
    a,c=c,a
if b<c:
    b,c=c,b
if a**2==b**2+c**2:
    print('直角三角形')
elif a**2<b**2+c**2:
    print('钝角三角形')
elif a**2>b**2+c**2:
    print('锐角三角形')