# cook your dish here
t = int(input())
for _ in range(t):
    n = int(input())
    lamps = [0] * (n + 1)  # 1-indexed, 0 = off, 1 = on
    
    for k in range(1, n + 1):
        # Toggle all multiples of k
        for j in range(k, n + 1, k):
            lamps[j] ^= 1
        # If lamp k is on, toggle lamp k+1
        if lamps[k] == 1 and k + 1 <= n:
            lamps[k + 1] ^= 1
    
    print(sum(lamps[1:]))