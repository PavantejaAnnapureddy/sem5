class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if n == 1:
            return 0
        
        half = 2 ** (n - 2)  # length of row n-1
        
        if k <= half:
            # First half: same as row n-1
            return self.kthGrammar(n - 1, k)
        else:
            # Second half: complement of row n-1
            return 1 - self.kthGrammar(n - 1, k - half)