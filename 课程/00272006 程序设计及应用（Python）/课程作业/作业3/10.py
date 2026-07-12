num,n = eval(input('请输入两个数：'))
for x in range(num-1,1,-1):
    count = 0
    for y in range(2, x):
        if x % y == 0:
            count += 1
    if count == 0:
        n -= 1
        if n == 0:
            print(x)
            break