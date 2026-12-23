# BROKENKEYS

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Broken Keys

Chef's keyboard has $26$ keys, one for each lowercase letter from `a` to `z`. Some of the keys (possibly none) are **broken**. When a broken key is pressed, its letter is typed **twice** instead of once. All the other keys type their letter once, as usual.

Chef typed a string $S$ of length $N$ using this keyboard, without using backspace.

Find all the keys that **could** be broken.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of two lines of input.
- The first line of each test case contains a single integer $N$ — the length of the string $S$.
- The second line contains the string $S$.
### Output Format

For each test case, output on a new line a string containing the letters of all the keys that could be broken, in **alphabetical order** and without spaces.

If no key could be broken, output an empty line.

### Constraints
- $1 \leq T \leq 100$
- $2 \leq N \leq 100$
- $S$ consists only of lowercase English letters.
### Sample 1:
Input
Output
```
2
5
aabbb
6
cheeff
```
```
acdefghijklmnopqrstuvwxyz
abdefgijklmnopqrstuvwxyz
```
### Explanation:

 **Test case $1$:** Chef could have pressed a broken key `a` once, and then a working key `b` three times. The key `b` can't be broken, since a broken key can't type exactly three letters `b` in a row. All the other keys were never pressed, so they could be broken too.

 **Test case $2$:** The letters `c` and `h` were typed only once, so these two keys can't be broken. The keys `e` and `f` could be broken.

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T15:58:16.116Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/BROKENKEYS)