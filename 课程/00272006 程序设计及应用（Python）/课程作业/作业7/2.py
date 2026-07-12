import random
nums=[random.randint(0,100) for i in range(100)]
diff_nums=set(nums)
result={}
for i in diff_nums:
    result[i]=nums.count(i)
print(sorted(result.items(),reverse=True))