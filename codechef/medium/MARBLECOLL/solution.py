# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    a.sort()
    min_cost = float('inf')
    prefix = 0
    for k in range(1, n+1):
        prefix += a[k-1]
        cost = prefix + 2 * (n - k) * a[0]
        min_cost = min(min_cost, cost)
    print(min_cost)