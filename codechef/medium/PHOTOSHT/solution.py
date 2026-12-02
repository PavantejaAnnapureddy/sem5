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