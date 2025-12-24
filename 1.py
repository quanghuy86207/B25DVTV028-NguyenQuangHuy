n = list(map(int,input().split()))
n.sort()
m = int(input())
ds = []

for i in range(len(n)):
    if i !=0:
        if i%m==0:
            ds.append(n[i])
            continue
tong = sum(ds)
print(ds)
print(tong)