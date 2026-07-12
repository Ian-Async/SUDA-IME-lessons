def inittxt():
    f=open("Aesop's Fables.txt",'r')
    text=f.read()
    text=text.lower()
    excludechars='~`!@#$%^&*()_+=-,./<>?:;{}[]\|"\''
    for ch in excludechars:
        text=text.replace(ch,' ')
    f.close()
    return text

alltxt=inittxt()
allwords=alltxt.split()
counts={}       #生成空字典
for w in allwords:
    counts[w]=counts.get(w,0)+1
items=list(counts.items())
items.sort(key=lambda x:x[1],reverse=True)
for i in range(40):
    word,count=items[i]
    print('{0:<10}{1:>5}'.format(word,count))
    
