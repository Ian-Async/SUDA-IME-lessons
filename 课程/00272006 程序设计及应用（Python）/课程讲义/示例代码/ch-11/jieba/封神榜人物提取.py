import jieba
f=open('封神演义.txt','r')
text=f.read()
f.close()
allwords=jieba.lcut(text)
counts={}       #生成空字典
for w in allwords:
    if len(w)>1:
        counts[w]=counts.get(w,0)+1
items=list(counts.items())
items.sort(key=lambda x:x[1],reverse=True)
for i in range(40):
    word,count=items[i]
    print('{0:<10}{1:>5}'.format(word,count))