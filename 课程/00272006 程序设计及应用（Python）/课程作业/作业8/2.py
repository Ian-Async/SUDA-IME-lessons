import re#引号内输入具体文章
with open ('','r+') as f:
    text=f.read()
    result=re.sub('','',text)
with open('','w+') as f1:
    f1.write(result)