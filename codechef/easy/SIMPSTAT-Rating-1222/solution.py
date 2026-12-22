t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    a.sort()
    remaining = a[k:n - k]
    avg = sum(remaining) / len(remaining)
    print(f"{avg:.6f}")