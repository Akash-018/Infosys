class Solution:
    def detectCycle(self, arr):
        visited = set()

        for x in arr:
            if x in visited:
                return True
            visited.add(x)

        return False


obj = Solution()
print(obj.detectCycle([1, 2, 3, 4, 7, 5]))
