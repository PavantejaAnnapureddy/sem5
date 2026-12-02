# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    s = list(input().strip())
    ops = 0
    
    for i in range(2, n):
        if s[i] == s[i-1] == s[i-2]:
            # need to change s[i]
            # pick a char different from s[i-1] and s[i+1] (if exists)
            forbidden = {s[i-1]}
            if i + 1 < n:
                forbidden.add(s[i+1])
            for c in 'abcdefghijklmnopqrstuvwxyz':
                if c not in forbidden:
                    s[i] = c
                    break
            ops += 1
    
    print(ops)