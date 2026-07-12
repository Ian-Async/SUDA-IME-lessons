import random
nums=[random.randint(0,100) for i in range(200)]
diff_nums=set(nums)
result={}
for i in diff_nums:
    result[i]=nums.count(i)
print(sorted(result.items(),key=lambda item:item[1],reverse=True))