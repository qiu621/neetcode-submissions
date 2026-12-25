class Solution:
    def countSubstrings(self, s: str) -> int:
        counts = 0
        def _expand(i, j):
            nonlocal counts
            while i >= 0 and j < len(s) and s[i] == s[j]:
                counts += 1
                i -= 1 
                j += 1 


        for i in range(len(s)):
            _expand(i-1, i)
            _expand(i, i)
        return counts
        