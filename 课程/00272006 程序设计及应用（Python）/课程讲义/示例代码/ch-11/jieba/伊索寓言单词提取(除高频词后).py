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
  
excludes={'the','of','and','a','to','in','is','you','that','it',
          'he','was','for','on','are','as','with','his','they','i',
          'at','be','this','have','from','or','one','had','by','word',
          'but','not','what','all','were','we','when','your','can','said',
          'there','use','an','each','which','she','do','how','their','if',
          'will','up','other','about','out','many','then','them','these','so',
          'some','her','would','make','like','him','into','time','has','look',
          'two','more','write','go','see','number','no','way','could','people',
          'my','than','fist','water','been','call','who','oil','its','now',
          'find','long','down','day','did','get','come','made','may','part'}
for w in excludes:
    if counts.get(w,0)!=0:
        counts.pop(w)

items=list(counts.items())
items.sort(key=lambda x:x[1],reverse=True)
for i in range(40):
    word,count=items[i]
    print('{0:<10}{1:>5}'.format(word,count))
    
