a,b = eval(input('输入两个整数：'))
num = 0
for x in range(a,b+1):
    for y in str(x):
        if y == '3':
            num += 1
print(num)