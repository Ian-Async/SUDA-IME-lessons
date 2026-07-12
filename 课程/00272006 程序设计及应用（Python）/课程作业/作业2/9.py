a=input("请输入带单位'厘米'或'英寸'的长度：")
if a[-1] in ['米']:
    b=0.3937*eval(a[0:-2])
    print('{}英寸'.format(b))
elif a[-1] in ['寸']:
    b=2.54*eval(a[0:-2])
    print('{}厘米'.format(b))
else:
    print("输入格式错误")