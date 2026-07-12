import random
a=[random.randint(0,1000) for i in range(100)]
diff_a=set(a)
b={}
for i in diff_a:
    b[i]=a.count(i)
print(sorted(b.items()))