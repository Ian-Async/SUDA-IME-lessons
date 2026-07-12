num = input("请输入一个数字：")
dict = {}
for l in num:
    if dict.get(l) is None:
        dict[l] = 1
    else:
        dict[l] += 1
print(dict)