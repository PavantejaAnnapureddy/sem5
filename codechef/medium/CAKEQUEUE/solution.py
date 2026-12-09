# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    order = sorted(range(n), key=lambda i: (a[i], i))
    print(' '.join(str(i+1) for i in order))