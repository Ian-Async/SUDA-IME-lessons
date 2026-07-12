import random
Chinese = set()
Math = set()
English = set()
def func(s:set):
    while len(s) < 20:
        s.add(random.randint(50,100))
func(Chinese)
func(Math)
func(English)
print(Chinese,Math,English,sep="\n")