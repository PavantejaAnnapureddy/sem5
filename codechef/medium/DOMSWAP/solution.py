# cook your dish here
t = int(input())
for _ in range(t):
    n, x, y = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    x -= 1
    y -= 1
    
    lo, hi = min(b[x], b[y]), max(b[x], b[y])
    
    s = 0
    for i in range(n):
        if lo < b[i] < hi:
            s += a[i]
    
    ans = a[x] * a[y] + (a[x] + a[y]) * s
    print(ans)