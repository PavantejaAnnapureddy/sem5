# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    score = 0
    for i in range(n):
        if s[i] == '1':
            if i == 0 or s[i-1] == '0':
                score += 1
            else:
                score += 2
    print(score)