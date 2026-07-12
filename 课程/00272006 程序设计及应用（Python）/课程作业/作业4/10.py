a=1
b=1
j=1
k=0
sum=0
for i in range(1,21):
    c=a+b
    l=j+k
    t=c/l
    sum=sum+t
    b=a
    a=c
    k=j
    j=l
print(sum)