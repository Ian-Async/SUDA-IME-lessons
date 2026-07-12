a,b,c,d = eval(input('请输入四个水管单独注水注满需要的时间：'))
va,vb,vc,vd = 1/a,1/b,1/c,1/d
v = va+vb+vc+vd
t = 1/v
print('同时开启四个水管需要{}小时注满'.format(t))