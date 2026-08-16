class Solution:
    def numDistinct(self, s, t):
        rows = len(s) + 1
        cols = len(t) + 1

        dp = [[0 for j in range(cols)] for i in range(rows)]

        for i in range(rows):
            dp[i][0] = 1

        for i in range(1, rows):
            for j in range(1, cols):
                dp[i][j] = dp[i - 1][j]

                if s[i - 1] == t[j - 1]:
                    dp[i][j] += dp[i - 1][j - 1]

        return dp[len(s)][len(t)]
