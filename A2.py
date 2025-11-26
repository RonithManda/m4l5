a=[1,2,3,4,5]
b=["a","b","c","d","e"]
r=list(zip(a,b))
print(r)
for a,b in zip(a,b[::-1]):
    print(a,b)