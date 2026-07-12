jz=eval(input('请输入礼物价格（价格之间用,间隔）：'))
total=eval(input('请输入总金额：'))
n=0
for dj in jz:
    x=total//dj
    total=total%dj
    if x!=0:
        print('价值{}的礼物{}件'.format(dj,x))
        n=n+x
    if total==0:
        break
print('共选取了{}件礼物，剩余{}'.format(n,total))
