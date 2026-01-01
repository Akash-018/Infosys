class Solution:
    def appearstwice(self, arr):
        seen = set()
        for x in arr:
            if x in seen:
                return x
            seen.add(x)
        return -1

obj = Solution()
print(obj.appearstwice([1, 2, 3, 4, 2, 5]))
