class Solution:
    def powerof2(self, n):
        return n > 0 and (n & (n - 1)) == 0

obj = Solution()
print(obj.powerof2(8))
