class Solution:
    def minCoins(self, coins, V):
        dp = [float('inf')] * (V + 1)
        dp[0] = 0

        for i in range(1, V + 1):
            for coin in coins:
                if coin <= i:
                    dp[i] = min(dp[i], 1 + dp[i - coin])

        if dp[V] == float('inf'):
            return -1
        return dp[V]


obj = Solution()
print(obj.minCoins([1,2], 11))
