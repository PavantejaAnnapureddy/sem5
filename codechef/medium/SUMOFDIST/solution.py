# cook your dish here
t = int(input())
for _ in range(t):
    A, B, D = map(int, input().split())
    g = abs(A - B)
    if D < g or (D - g) % 2 != 0:
        print(0)
    elif D == g:
        print(g + 1)
    else:
        print(2)