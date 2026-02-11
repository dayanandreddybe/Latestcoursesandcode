s="Learning python is very easy"
vowels={'a','e','i','o','u'}
d={}
for x in s:
if x in vowels:
d[x]=d.get(x,0)+1
for k,v in d.items():
print(k,v)
