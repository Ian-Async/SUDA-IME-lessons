n = 0
for i in range(2, 100):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        print(i, end='\t')
        n += 1
        if n==5:
            n = 0
            print()