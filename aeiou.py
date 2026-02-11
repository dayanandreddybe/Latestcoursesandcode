s="hello how are you"
vowels={"a","e","i","o","u","A","E","I","O","U"}
d={}
for x in s:
    if x in vowels:
        d[x]=d.get(x,0)+1

for k,v in d.items():
    print(k,v)