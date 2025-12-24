n = list(map(int,input().split()))
m = n
n.sort()
n = set(n)
n = list(n)
ds = []
for i in n:
    a = m.count(i)
    ds.append(a)





print(n)
print(m)
print(ds)