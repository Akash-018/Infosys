class Solution:
    def minSwaps(self, arr):
        def count_swaps(target):
            swaps = 0
            pos = 0

            for i in range(len(arr)):
                if arr[i] % 2 == target:
                    swaps += abs(i - pos)
                    pos += 1
            return swaps

        # Case 1: Evens first (target = 0)
        even_first = count_swaps(0)

        # Case 2: Odds first (target = 1)
        odd_first = count_swaps(1)

        return min(even_first, odd_first)


obj = Solution()
print(obj.minSwaps([1, 2, 3, 4, 5, 6,7,8,9,10]))
