e = 100
count=0
i=-1
while i <(e//5+1):
    i+=1
    b=(e-5*i)//2+1
    g=-1
    while g<b:
        g+=1
        c=e-5*i-g*2+1
        h=-1
        while h<c:
            h+=1
            if 5*i+g*2+h==e:
                count+=1
print(count)
