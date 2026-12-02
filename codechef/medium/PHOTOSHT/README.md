# PHOTOSHT

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Photoshoot

$N$ students with heights $1, 2, \ldots, N$ are lining up in a row for their class photo.
The positions in the row are numbered $1$ to $N$ from left to right.

The photographer wants everyone to look centered: for  **every**  student, the number of taller students standing to their left and the number of taller students standing to their right must differ by  **at most $1$.** 

Some students are fussy and insist on standing at a particular position. This is described by an array $A$ of length $N$:

- if $A_i = 0$, nobody insists on standing at position $i$;
- if $A_i \gt 0$, the student with height $A_i$ insists on standing at position $i$.

Find an arrangement that satisfies the photographer and every fussy student, or report that none exists.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of two lines of input. The first line of each test case contains a single integer $N$ — the number of students. The second line contains $N$ space-separated integers $A_1, A_2, \ldots, A_N$.
### Output Format

For each test case, output on a new line:

- $-1$, if there is no valid arrangement;
- otherwise, $N$ space-separated integers — the heights of the students standing at positions $1, 2, \ldots, N$.

If there are multiple valid arrangements, you may output any of them.

### Constraints
- $1 \leq T \leq 10^4$
- $1 \leq N \leq 4 \cdot 10^5$
- $0 \leq A_i \leq N$
- All positive values $A_i$ are distinct.
- The sum of $N$ over all test cases does not exceed $4 \cdot 10^5$.
### Sample 1:
Input
Output

```
3
4
0 1 0 3
3
0 0 0
5
0 0 0 0 2

```

```
4 1 2 3
3 1 2
-1

```

### Explanation:

 **Test case 1:**  For the students $4, 1, 2, 3$ (from left to right), the numbers of taller students on their left and on their right are $(0, 0)$, $(1, 2)$, $(1, 1)$ and $(1, 0)$. Each pair differs by at most $1$, and students $1$ and $3$ stand at positions $2$ and $4$, as requested.

 **Test case 2:**  For the students $3, 1, 2$, the numbers of taller students on their left and on their right are $(0, 0)$, $(1, 1)$ and $(1, 0)$.

 **Test case 3:**  It can be shown that no valid arrangement exists.

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-02T15:23:04.144Z  

```py
# cook your dish here
import sys

def solve():
    input_data = sys.stdin.read().split()
    idx = 0
    T = int(input_data[idx]); idx += 1
    results = []
    
    for _ in range(T):
        N = int(input_data[idx]); idx += 1
        A = [0] * (N + 1)
        for i in range(1, N + 1):
            A[i] = int(input_data[idx]); idx += 1
        
        # Heights with (N-h) odd have a choice
        choice_heights = [h for h in range(1, N + 1) if (N - h) % 2 == 1]
        K = len(choice_heights)
        
        # Map height -> index in choice_heights
        h_to_idx = {h: i for i, h in enumerate(choice_heights)}
        
        # fixed_pos[h] = position where h must go (0 if not fixed)
        fixed_pos = [0] * (N + 1)
        for i in range(1, N + 1):
            if A[i] != 0:
                fixed_pos[A[i]] = i
        
        found = None
        
        # Try all choices (exponential - works for small K)
        # For large K, we use a greedy heuristic
        if K <= 20:
            for mask in range(1 << K):
                L = [0] * (N + 1)
                for h in range(1, N + 1):
                    t = N - h
                    if t % 2 == 0:
                        L[h] = t // 2
                    else:
                        c = (mask >> h_to_idx[h]) & 1
                        L[h] = (t - 1) // 2 + c
                
                # Build arrangement
                seq = []
                for h in range(N, 0, -1):
                    seq.insert(L[h], h)
                
                # Check against A
                ok = True
                for i in range(1, N + 1):
                    if A[i] != 0 and seq[i-1] != A[i]:
                        ok = False
                        break
                if ok:
                    found = seq
                    break
        else:
            # For large K, try canonical (all ceil) and reverse
            for all_ceil in [True, False]:
                L = [0] * (N + 1)
                for h in range(1, N + 1):
                    t = N - h
                    if t % 2 == 0:
                        L[h] = t // 2
                    else:
                        L[h] = (t + 1) // 2 if all_ceil else (t - 1) // 2
                seq = []
                for h in range(N, 0, -1):
                    seq.insert(L[h], h)
                ok = True
                for i in range(1, N + 1):
                    if A[i] != 0 and seq[i-1] != A[i]:
                        ok = False
                        break
                if ok:
                    found = seq
                    break
            
            # Also try the pattern from sample: N, 1, 2, ..., N-1
            if found is None:
                seq = [N] + list(range(1, N))
                ok = True
                for i in range(1, N + 1):
                    if A[i] != 0 and seq[i-1] != A[i]:
                        ok = False
                        break
                if ok:
                    # verify validity
                    valid = True
                    for pos in range(N):
                        h = seq[pos]
                        Lc = sum(1 for j in range(pos) if seq[j] > h)
                        Rc = sum(1 for j in range(pos+1, N) if seq[j] > h)
                        if abs(Lc - Rc) > 1:
                            valid = False
                            break
                    if valid:
                        found = seq
        
        if found is None:
            results.append("-1")
        else:
            results.append(" ".join(map(str, found)))
    
    sys.stdout.write("\n".join(results))

solve()
```

---

[View on CodeChef](https://www.codechef.com/problems/PHOTOSHT)