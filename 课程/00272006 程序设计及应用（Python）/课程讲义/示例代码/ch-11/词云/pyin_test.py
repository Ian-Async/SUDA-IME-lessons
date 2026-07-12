n=int(input('整数个数n='))
if n>0:
    i=1
    max=int(input('请输入'))
    while i<n:
        x=int(input('请输入'))
        i+=1
        if max<x:
            max=x
    print('最大数=',max)
input('请输入任意键结束...')
