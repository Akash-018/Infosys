class Solution:
    def minimumPlatforms(self, arr, dep):
        n = len(arr)

        arr.sort()
        dep.sort()

        platforms = 1
        max_platforms = 1

        i = 1  # arrival pointer
        j = 0  # departure pointer

        while i < n and j < n:
            if arr[i] <= dep[j]:
                platforms += 1
                i += 1
            else:
                platforms -= 1
                j += 1

            max_platforms = max(max_platforms, platforms)

        return max_platforms


obj = Solution()
arr = [900, 900, 900, 1100, 1100, 1100]
dep = [910, 1100, 1120, 15000, 1900, 2000]

print(obj.minimumPlatforms(arr, dep))
