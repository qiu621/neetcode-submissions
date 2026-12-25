class Solution:
    def longestPalindrome(self, s: str) -> str:
        best_i = best_j = 0
        def _expand(i, j):
            nonlocal best_i, best_j
            while i >= 0 and j < len(s) and s[i] == s[j]:
                if (j - i) > (best_j - best_i):
                    best_i, best_j = i, j
                i -= 1
                j += 1
            
        for i in range(len(s)):
            _expand(i, i)
            _expand(i-1, i)
        return s[best_i:best_j+1]


        