# HOSTLAMPS

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Hostel Lamps

The hostel corridor has $N$ lamps, numbered $1$ to $N$, and all of them are initially off. At night, the $N$ students of the hostel play a game. For $k = 1, 2, \ldots, N$ in this order, student $k$ does the following:

- Walk down the corridor and toggle every lamp whose number is a multiple of $k$ (an off lamp turns on, and an on lamp turns off).
- Then, if lamp $k$ is on at that moment, also toggle lamp $k + 1$ (if lamp $k + 1$ exists).

After all $N$ students have played, how many lamps are on?

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- The only line of each test case contains a single integer $N$ — the number of lamps and students.
### Output Format

For each test case, output on a new line the number of lamps that are on after all $N$ students have played.

### Constraints
- $1 \leq T \leq 100$
- $1 \leq N \leq 100$
### Sample 1:
Input
Output

```
5
1
2
3
4
5

```

```
1
2
3
3
3

```

### Explanation:

 **Test case 5:**  The lamps $1, 2, 3, 4, 5$ change as follows, where `1` means on:

- Student $1$ toggles every lamp, giving 11111. Lamp $1$ is on, so they toggle lamp $2$: 10111.
- Student $2$ toggles lamps $2$ and $4$, giving 11101. Lamp $2$ is on, so they toggle lamp $3$: 11001.
- Student $3$ toggles lamp $3$, giving 11101. Lamp $3$ is on, so they toggle lamp $4$: 11111.
- Student $4$ toggles lamp $4$, giving 11101. Lamp $4$ is off, so nothing else happens.
- Student $5$ toggles lamp $5$, giving 11100. Lamp $5$ is off, and there is no lamp $6$.

In the end, $3$ lamps are on.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-02T15:16:17.364Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/HOSTLAMPS)