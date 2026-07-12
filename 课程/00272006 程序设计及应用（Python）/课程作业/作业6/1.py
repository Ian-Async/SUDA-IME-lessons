v=str(input("请输入你的名、姓、年龄、居住城市："))
a=list(v.split())
b=["名","姓","年龄","居住城市"]
dic = {}
for x in range(len(a)):
    dic[b[x]] = a[x]
print(dic)