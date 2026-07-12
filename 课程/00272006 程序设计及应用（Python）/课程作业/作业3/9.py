for i in range(100,1000):
    for j in range(2,i):
        if i%j==0:
            break
    else:
        if (i%10+(i//10)%10)%10==i//100:
            print(i)