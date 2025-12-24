n = list(map(int,input().split()))
m = int(input())
ds = []
for i in range(len(n)-m+1):
    a = n[i:i+m]
    tong = sum(a)
    ds.append(tong)

min_ds = min(ds)
max_ds = max(ds)
kq = max_ds - min_ds
print(ds)
print(kq)