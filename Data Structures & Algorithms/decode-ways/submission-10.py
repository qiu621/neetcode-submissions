class Solution:
    def numDecodings(self, s: str) -> int:
        # dp[i] = number of ways to decode first i, inclusive
        # dp[i] = mappings(nums[i-1:i+1]) * dp[i-2]
        # dp[i] = 0 
        # dp[i-2] * 2  if prev is 1 or 2 and curr <= 6,
        # dp[i-1] otherwise
        # 012

        if s[0] == '0':
            return 0
        elif len(s) == 1:
            return 1

        dp = [0] * len(s)
        prev = 0
        curr = 1 if s[0] != '0' else 0 
        prev_letter = s[0]

        dp[0] = 1
        if s[1] == '0':
            dp[1] = 0 if s[0] not in ('1', '2') else 1
        elif s[0] in ('1', '2') and s[1] <= '6':
            dp[1] = 2
        else:
            dp[1] = 1

        prev_letter = s[1]
    
        for i in range(2, len(s)):
            if prev_letter == '0':
                if s[i] == '0':
                    dp[i] = 0
                else:
                    dp[i] = dp[i-1]
            else:
                if s[i] == '0':
                    dp[i] = dp[i-2] if prev_letter in ('1', '2') else 0
                elif prev_letter + s[i] <= '26':
                    dp[i] = dp[i-2] + dp[i-1]
                else:
                    dp[i] = dp[i-1]
            prev_letter = s[i]
        
        return dp[-1]
        