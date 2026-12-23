# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    
    cannot = set()
    i = 0
    while i < n:
        j = i
        while j < n and s[j] == s[i]:
            j += 1
        run_len = j - i
        if run_len % 2 == 1:
            cannot.add(s[i])
        i = j
    
    ans = ''.join(chr(c) for c in range(ord('a'), ord('z')+1) if chr(c) not in cannot)
    print(ans)