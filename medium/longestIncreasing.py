class Solution:
    def lincre(self, arr):
        n = len(arr)
        dp = [1] * n   # dp[i] = LIS ending at index i

        for i in range(n):
            for j in range(i):
                if arr[i] > arr[j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)


obj = Solution()
print(obj.lincre([10, 20,5,4,3,2,1]))
